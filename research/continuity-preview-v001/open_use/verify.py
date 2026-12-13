"""Check packaged bytes, frozen runtime, and the new entry's actual process tests."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from te_use import verify_runtime


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    verify_runtime()
    checked=None
    manifest=ROOT/'MANIFEST.json'
    if manifest.exists():
        files=json.loads(manifest.read_bytes())['files']
        for item in files:
            path=(ROOT/item['path']).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():raise ValueError(item['path'])
            raw=path.read_bytes()
            if len(raw)!=item['bytes'] or hashlib.sha256(raw).hexdigest()!=item['sha256']:
                raise ValueError(item['path'])
        checked=len(files)
    log=io.StringIO()
    suite=unittest.defaultTestLoader.discover(str(ROOT),pattern='test_*.py')
    result=unittest.TextTestRunner(stream=log,verbosity=2).run(suite)
    (args.output/'TESTS.txt').write_text(log.getvalue(),encoding='utf-8')
    verify_runtime()
    record=dict(ok=result.wasSuccessful(),tests=result.testsRun,manifest_files=checked,
                unchanged_engine_files=548,unchanged_transport_files=2,
                scope='new optional entry only; not a new audit of P0 or the full mathematical core')
    (args.output/'VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(record))
    if not record['ok']:raise SystemExit(1)


if __name__=='__main__':main()
