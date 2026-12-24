"""A two-visit exercise. Local only. Uses the public Waypoints commands."""
import argparse,json,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
root=Path(__file__).resolve().parent
host=root/'research/continuity-preview-v001'
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('room',type=Path)
p.add_argument('--actor',required=True)
p.add_argument('--ja',action='store_true')
s=p.add_subparsers(dest='action',required=True)
s.add_parser('begin').add_argument('question')
back=s.add_parser('return')
back.add_argument('reading')
back.add_argument('next')
back.add_argument('--id',default='second')
a=p.parse_args()
room=a.room.resolve()
def call(script,*args):
 r=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(script),'--workspace',str(room),*map(str,args)],capture_output=True,encoding='utf8')
 if r.returncode:raise SystemExit(r.stderr or r.stdout)
 return json.loads(r.stdout)['result']
def way(*args):return call(root/'waypoint.py',*args)
def te(*args):return call(host/'continuity.py',*args)
if any(not v.strip() for v in vars(a).values() if isinstance(v,str)):p.error('Empty field')
if a.action=='begin':
 text=('同じ15手を繰り返す。固定した15窓の値は毎周元に戻る。次に何を試す？' if a.ja else
       'The same 15 moves repeat. All 15 fixed views return to their starting values each round. What would you try next?')
 if room.exists():p.error('Choose a fresh directory.')
 room.mkdir(parents=True)
 te('init','--backend',host/'open_use/te_use.py','--work','Waypoints 2 exercise')
 src=room/'exercise.jsonl'
 msg=dict(type='response_item',timestamp=datetime.now(timezone.utc).isoformat(),payload=dict(type='message',role='user',content=[dict(type='input_text',text='W2-DEMO | '+text)]))
 src.write_text(json.dumps(msg)+'\n',encoding='utf8')
 ids=te('capture','--session',src,'--start-marker','W2-DEMO')['ids']
 way('mark','--actor',a.actor,'--id','first','--after',ids[0],'--question',a.question)
 print('Saved / 記録済み',a.question)
 print('Open FINDINGS.md / FINDINGS.md を開いてください')
else:
 if not (room/'exercise.jsonl').is_file():p.error('Use the room created by begin.')
 way('reread','--actor',a.actor,'--mark','first','--id',a.id,'--reading',a.reading,'--next',a.next)
 print(json.dumps(way('read','--id',a.id,'--radius','0'),ensure_ascii=False,indent=2))
