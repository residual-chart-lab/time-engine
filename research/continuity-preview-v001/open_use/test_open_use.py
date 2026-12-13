"""Actual subprocess tests of the new entry, including refusal and old archives."""
import hashlib
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parent


class EntryChecks(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='open-use-check-',dir=ROOT.parent)
        self.base=Path(self.temp.name)
        self.ws=self.base/'notebook'
    def tearDown(self):
        self.temp.cleanup()
    def call(self, operation, *args, ok=True):
        run=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(ROOT/'te_use.py'),operation,
            '--workspace',str(self.ws),*map(str,args)],capture_output=True,timeout=60)
        value=json.loads(run.stdout)
        self.assertEqual(run.returncode==0,ok,(run.returncode,value,run.stderr.decode('utf-8','replace')))
        return value
    def state(self):
        return json.loads((self.ws/'STATE.json').read_bytes())
    def source(self, text='原文\n  🌿\t**保持**\n'):
        path=self.base/'source.txt';path.write_bytes(text.encode('utf-8'))
        return path
    def test_source_interpretation_action_and_archive_have_distinct_retained_records(self):
        self.call('init')
        source=self.source()
        self.call('put','--id','source-1','--file',source)
        before=self.state()['episodes'][0]['checkpoint']
        actual=self.call('read','--id','source-1')['value']
        self.assertEqual(actual['text'].encode('utf-8'),source.read_bytes())
        self.assertEqual(actual['original_utf8_sha256'],hashlib.sha256(source.read_bytes()).hexdigest())
        note=self.base/'reading.json';note.write_text('{"reading":"今回の根拠として読んだ"}',encoding='utf-8')
        self.call('record','--id','reading-1','--kind','interpretation','--references','source-1','--file',note)
        self.call('rollover')
        self.call('record','--id','action-1','--kind','action','--references','reading-1','--file',note)
        old=self.call('read','--id','source-1')
        self.assertEqual(old['value'],actual)
        self.assertEqual(old['episode'],'episode-001')
        self.assertEqual(self.call('read','--id','reading-1')['value']['kind'],'interpretation')
        self.assertEqual(self.call('read','--id','action-1')['value']['kind'],'action')
        self.assertEqual(hashlib.sha256((self.ws/before['file']).read_bytes()).hexdigest(),before['sha256'])
    def test_declared_non_use_does_not_erase_observed_reads_or_become_an_inference(self):
        self.call('init');source=self.source()
        self.call('put','--id','s','--file',source);self.call('read','--id','s')
        self.call('usage','--id','u','--use','not_needed','--reason','今回の仕事には不要だった')
        value=self.call('read','--id','u')['value']
        self.assertEqual(value['declared']['use'],'not_needed')
        self.assertEqual(value['observed']['source_reads'],['s'])
        self.assertEqual(value['declared']['assurance'],'caller_self_report')
    def test_missing_reference_and_duplicate_id_refuse_without_replacing_old_source(self):
        self.call('init');source=self.source()
        self.call('put','--id','s','--file',source)
        before=(self.ws/'STATE.json').read_bytes()
        obj=self.base/'note.json';obj.write_text('{}',encoding='utf-8')
        self.call('record','--id','n','--references','missing','--file',obj,ok=False)
        self.call('put','--id','s','--file',source,ok=False)
        self.assertEqual((self.ws/'STATE.json').read_bytes(),before)
        self.assertEqual(self.call('read','--id','s')['value']['text'],source.read_text(encoding='utf-8'))
    def test_changed_checkpoint_does_not_pass_the_retained_external_hash(self):
        self.call('init');self.call('put','--id','s','--file',self.source())
        cp=self.state()['episodes'][0]['checkpoint']
        p=self.ws/cp['file'];p.write_bytes(p.read_bytes()+b' ')
        result=self.call('read','--id','s',ok=False)
        self.assertFalse(result['execution_succeeded'])
    def test_probe_observes_real_capabilities_and_does_not_overwrite_existing_folder(self):
        path=self.base/'probe'
        result=self.call('probe','--output',path)
        self.assertTrue(result['ok'])
        self.assertTrue(all(v['status']=='available' for v in result['capabilities'].values()))
        before=(path/'CAPABILITIES.json').read_bytes()
        fail=self.call('probe','--output',path,ok=False)
        self.assertEqual(fail['failure']['category'],'invalid_destination')
        self.assertEqual(fail['capabilities']['write']['status'],'untested')
        self.assertEqual(fail['capabilities']['read']['status'],'untested')
        self.assertEqual((path/'CAPABILITIES.json').read_bytes(),before)
    def test_no_record_or_usage_is_required_to_start_and_inspect(self):
        self.call('init');status=self.call('status')
        self.assertEqual(status['observed']['source_reads'],[])
        self.assertEqual(status['episodes'][0]['entries'],{})
    def test_concurrent_reads_and_writes_keep_distinct_logs_and_all_records(self):
        self.call('init');self.call('put','--id','s','--file',self.source())
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures=[pool.submit(self.call,'read','--id','s') for _ in range(2)]
            for future in futures:
                self.assertIn('原文',future.result()['value']['text'])
        note=self.base/'note.json';note.write_text('{"value":1}',encoding='utf-8')
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures=[pool.submit(self.call,'record','--id',name,'--kind','note','--file',note)
                     for name in ('parallel-a','parallel-b')]
            for future in futures:self.assertTrue(future.result()['stored'])
        for name in ('parallel-a','parallel-b'):
            self.assertEqual(self.call('read','--id',name)['value']['payload'],{'value':1})
        ops=[json.loads(line) for line in (self.ws/'OPERATIONS.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertEqual(len(ops),7)
        self.assertTrue(all(op['ok'] for op in ops))
        self.assertEqual(len(list(self.ws.glob('transport-*.json'))),7)
        self.assertEqual(len(self.state()['episodes'][0]['entries']),3)
    def test_oversized_append_failure_keeps_original_checkpoint_and_can_continue(self):
        self.call('init');self.call('put','--id','s','--file',self.source())
        before=(self.ws/'STATE.json').read_bytes()
        huge=self.base/'huge.txt';huge.write_text('x'*140000,encoding='utf-8')
        self.call('put','--id','too-large','--file',huge,ok=False)
        self.assertEqual((self.ws/'STATE.json').read_bytes(),before)
        self.call('rollover')
        self.assertIn('原文',self.call('read','--id','s')['value']['text'])


if __name__=='__main__':unittest.main(verbosity=2)
