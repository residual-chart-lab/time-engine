"""Time Engine research, study 03. Standard Python 3.12 only."""
from pathlib import Path
import sys,cmath,math,csv,hashlib,itertools,functools,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from three import selection as s
if not __debug__: raise RuntimeError("Run with assertions")
raw=(root/"three/selection.py").read_bytes()
assert hashlib.sha1(b"blob %d\0"%len(raw)+raw).hexdigest()=="4d75509119ebd49e53ac7d4e553c560b7d9edb50"
TAU=2*math.pi
P=s.NextOneParams()
FULL=tuple(range(101))
T=5
END=120
def gap(k):
    return FULL[:k+1]+FULL[k+8:]
def insert(ids,i):
    return tuple(sorted(set(ids)|{i}))
def write(file,rows):
    with (root/file).open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def source(seed,dt):
    initial=s.NextOneState(0.,1.8,seed,0.)
    a=s.simulate_next_one(initial,P,dt=dt,steps=round(T/dt))
    tr=hashlib.sha256()
    for z in a:
        tr.update((z.phi.hex()+' '+z.ell.hex()+' '+z.z_re.hex()+' '+z.z_im.hex()+'\n').encode())
    return a,tr.hexdigest()

def display(a):
    return tuple((i,cmath.exp(3j*z.phi)) for i,z in enumerate(a))
def subset(tape,ids):
    return tuple(tape[i] for i in ids)
def increments(record,mode):
    for (i,q),(j,r) in zip(record,record[1:]):
        v=cmath.phase(r*q.conjugate())
        if mode=="forward": v%=TAU
        elif mode=="smooth" and j-i>1:
            # The preceding short segment or, at the left edge, the following one.
            n=next(k for k,t in enumerate(record) if t[0]==i)
            b,c=record[n-1:n+1] if n else record[1:3]
            ref=cmath.phase(c[1]*b[1].conjugate())*(j-i)/(c[0]-b[0])
            v+=TAU*round((ref-v)/TAU)
        yield i,j,v
def lift(record,mode="short"):
    # phi(0)=0. Resolve endpoint using its measured argument and the inferred integer.
    accum=math.fsum(v for i,j,v in increments(record,mode))
    arg=cmath.phase(record[-1][1])
    n=round((accum-arg)/TAU)
    assert abs(accum-arg-n*TAU)<1e-10
    return n,(arg+n*TAU)/3
def recover(u,record,mode="short"):
    n,phi=lift(record,mode)
    return n,u*cmath.exp(1j*P.transport*phi)
def continuation(state,dt):
    @functools.lru_cache(None)
    def run(z):
        st=s.NextOneState(state.phi,state.ell,z.real,z.imag)
        a=s.simulate_next_one(st,P,dt=dt,steps=round((END-T)/dt),record_every=round(1/dt))
        out=a[-1]
        branch=s.selected_branch(out)
        assert branch is not None and abs(out.z)>1 and s.branch_lock_error(out)<.004
        assert all(s.selected_branch(q)==branch for q in a[-11:])
        return branch,s.branch_lock_error(out)
    return run

