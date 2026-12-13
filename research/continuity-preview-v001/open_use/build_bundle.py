"""Seal a fresh optional-entry candidate without modifying older distributions."""
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

ROOT=Path(__file__).resolve().parent


def main():
    evidence=ROOT/'evidence'
    evidence.mkdir(exist_ok=False)
    verified=ROOT.parent/'time-engine-open-use-publication-20261111/development-check'
    for name in ('VERIFICATION.json','TESTS.txt'):
        shutil.copyfile(verified/name,evidence/name)
    files=[]
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc' or p.name=='MANIFEST.json':continue
        raw=p.read_bytes()
        files.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
    with (ROOT/'MANIFEST.json').open('x',encoding='utf-8',newline='\n') as out:
        json.dump(dict(files=files),out,ensure_ascii=False,sort_keys=True,indent=2);out.write('\n')
    archive=ROOT.parent/(ROOT.name+'.zip')
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name in [f['path'] for f in files]+['MANIFEST.json']:
            info=zipfile.ZipInfo(ROOT.name+'/'+name,date_time=(2026,11,11,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,(ROOT/name).read_bytes())
    result=dict(path=str(archive),sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),
                bytes=archive.stat().st_size,files=len(files)+1)
    with archive.with_suffix('.zip.sha256').open('x',encoding='ascii') as out:
        out.write(result['sha256']+'  '+archive.name+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
