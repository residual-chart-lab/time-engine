"""Waypoints 2 | offline research checks. Run with --full for motion and transfer."""
import argparse
import cmath
from collections import Counter, deque
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import tau
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Use Python without -O")
sys.dont_write_bytecode = True
BASE = ('ABCD', 'BADC', 'CDAB', 'DCBA')
V = BASE[0]
H = tuple(range(9))

def pose(f, q):
    row = BASE[V.index(f)]
    return f + row[1+q:] + row[1:1+q]

def pick(h):
    return ((h+1)//3) % 3

def inc(h, q):
    return (h + (q-h+1)%3-1) % 9

def expand(seq):
    return [(f,t) for f,q in seq for t in ((q,0) if q else (0,))]

def trial(word, h=0, mask=None):
    row = V
    log = []
    for i,(f,q) in enumerate(word,1):
        target = row[1+pick(h)]
        seen = target == f if mask is None else bool(mask & (1 << (i-1)))
        old = h
        if seen:
            h = inc(h,q)
        row = pose(f,q)
        log.append([i, f, q, target, int(seen), old, h, row[1+pick(h)]])
    assert row == V
    return h, log

def orbit(m, h=0):
    states = []
    while h not in states:
        states.append(h)
        h = m[h]
    k = states.index(h)
    return states[:k], states[k:]

def period(a):
    return next(n for n in range(1,len(a)+1) if a[n:]+a[:n] == a)

# Only three possible candidate slots before a turn. A front equal to the old
# front is never a match. One of nine maps or the identity acts on h.
GEN = {(p,q):tuple(inc(h,q) if pick(h)==p else h for h in H)
       for p,q in product(range(3),repeat=2)}

def closure():
    done = {H}
    todo = deque([H])
    periods = set()
    while todo:
        m = todo.popleft()
        periods.update(len(orbit(m,i)[1]) for i in H)
        for g in GEN.values():
            y = tuple(g[i] for i in m)
            if y not in done:
                done.add(y)
                todo.append(y)
    assert len(done)==56899 and periods=={1,2,3,4,5}
    return dict(maps=len(done), periods=sorted(periods))

def orders(prefix='A',left=(3,3,3)):
    if not sum(left):
        if prefix[-1]=='A':
            yield prefix[1:]
        return
    for i,f in enumerate('BAD'):
        if left[i] and f != prefix[-1]:
            yield from orders(prefix+f,tuple(v-(j==i) for j,v in enumerate(left)))

def family():
    counts, visible, immediate = Counter(),Counter(),Counter()
    examples={}
    for s in orders():
        for cols in product(permutations(range(3)),repeat=3):
            tab = dict(zip('BAD',map(iter,cols)))
            seq = [(f,next(tab[f])) for f in s]
            # Every packet ends at q=0. In a two-step packet, the
            # repeated front cannot pass the candidate gate a second time.
            m = H
            prev = 'A'
            for f,q in seq:
                g = GEN[pose(prev,0).index(f)-1,q]
                m = tuple(g[i] for i in m)
                prev = f
            pre, cyc = orbit(m)
            n = len(cyc)
            counts[n]+=1
            visible[period([pick(h) for h in cyc])]+=1
            if not pre:
                immediate[n]+=1
                examples.setdefault(n, dict(packets=seq,cycle=cyc))
            # Check the fast packet composition against the literal rule
            # for all starting values of h on every ordering.
            events=expand(seq)
            assert m == tuple(trial(events,h)[0] for h in H)
    assert counts=={1:9270,2:42,3:144,4:42,5:6}
    return dict(total=sum(counts.values()),eventual_h=counts,
                eventual_candidate=visible,from_start_h=immediate,examples=examples)

def repeated_schedule(word):
    counts=Counter()
    for mask in range(1<<len(word)):
        def after(h):
            for i,(_,q) in enumerate(word):
                if mask>>i & 1:
                    h=inc(h,q)
            return h
        x=after(0)
        y=after(x)
        z=after(y)
        assert after(z)==x
        counts[1 if x==y else 3]+=1
    return counts

def example(s,lab):
    word=expand(zip('BDBDADABA',map(int,s)))
    assert len(word)==15
    m=tuple(trial(word,h)[0] for h in H)
    pre,cyc=orbit(m)
    for n in range(1,16):
        mask=sum(1<<i for i,(f,q) in enumerate(word) if n>>V.index(f)&1)
        assert trial(word,mask=mask)[0]==0
    assert not pre
    out=dict(word=word,transition=m,cycle=cyc,signs=''.join(V[1+pick(i)] for i in cyc),
             trace=[trial(word,h)[1] for h in cyc],schedules=repeated_schedule(word))
    return out

def motion(lab):
    sys.path.insert(0,str(lab/'research/choice'))
    import experiment as e
    assert e.P.transport==0.30
    out={}
    for dt in (.005,.0025):
        rows=[]
        for seed in (1e-4,1e-7):
            a=e.source(seed,dt)[0][-1]
            go=e.continuation(a,dt)
            rows.append(''.join(str(go(a.z*cmath.exp(1j*j*tau/10))[0]) for j in range(10)))
        assert rows==['1222000111','2222000111']
        out[str(dt)]=rows
    states=list(product((0,1),(0,-1)))
    def ans(state,j):
        a,k=state
        return int(rows[a][(k+j)%10])
    def identifies(js):
        return all(a==b or any(ans((a,k),j)!=ans((b,l),j) for j in js)
                   for (a,k),(b,l) in product(states,repeat=2))
    assert not any(identifies(js) for js in combinations(range(10),2))
    assert identifies((4,0,1))
    for st in states:
        assert ans(st,{0:0,2:1}[ans(st,4)])==st[0]+1
    return out

def rank(a):
    a=[row[:] for row in a]
    r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        for i in range(r+1,len(a)):
            k=a[i][j]/a[r][j]
            a[i]=[x-k*y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def transfer(base):
    path=base/'research/specimen-06'
    sys.path[:0]=[str(path/'transfer'),str(path),str(base/'integrations/inquiry')]
    import rr61_study,expanded
    rows=expanded.run(rr61_study)['rows']
    assert len(rows)==49 and sum(r['foreign'] for r in rows)==42
    old=json.loads((path/'transfer/receipt.json').read_text(encoding='utf-8'))['rows']
    for r in old:
        assert r in rows
    a,m=([[None]*7 for _ in range(7)] for _ in range(2))
    for row in rows:
        i,j=row['recipient'],row['head_origin']
        assert list(map(Fraction,row['endpoint']))==[-1,0,0,0]
        for b,key in [(a,'head_kernel'),(m,'correction_at_recipient_context')]:
            v,*rest=map(Fraction,row[key])
            assert not any(rest)
            b[i][j]=v
        assert a[i][j]*m[i][j]==1
    assert (rank(a),rank(m))==(2,7)
    return dict(rank=[rank(a),rank(m)],native=7,exception=42,
                A=[[str(x) for x in row] for row in a],M=[[str(x) for x in row] for row in m])

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--full', action='store_true')
    full=cli.parse_args().full
    lab=Path(__file__).resolve().parent
    out=dict(columns='step front phase prior_candidate read h_before h_after next_candidate',
             five=example('210210210',lab),control=example('012210210',lab),
             closure=closure(),family=family())
    assert out['five']['cycle']==[0,7,5,4,2] and out['control']['cycle']==[0]
    if full:
        out['motion']=motion(lab)
        out['te']=transfer(lab)
    print(json.dumps(out,ensure_ascii=False,indent=2))
