import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS=Path(__file__).resolve().parents[1]/'skills/edit-podcast/scripts'
sys.path.insert(0,str(SCRIPTS))
from build_review import build, validate
from make_review_demo import create

class ReviewContractTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)
        self.data=create(self.path)
    def test_generated_demo_has_actual_media_and_full_coverage(self):
        import hashlib, wave
        for m in self.data['media']:
            p=self.path/(m['id']+'.wav')
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),m['sha256'])
            with wave.open(str(p)) as f:self.assertEqual(f.getnframes()/f.getframerate(),m['duration'])
        self.assertIn('逐项剪辑审核', (self.path/'review.html').read_text())
    def test_missing_edit_is_rejected(self):
        self.data['items'].pop()
        with self.assertRaisesRegex(ValueError,'complete edit-ledger'):validate(self.data)
    def test_move_requires_both_orders(self):
        del self.data['items'][1]['after']['order']
        with self.assertRaisesRegex(ValueError,'surrounding orders'):validate(self.data)
    def test_proposal_cannot_claim_rendered_audio(self):
        self.data['items'][1]['execution']='proposal'
        with self.assertRaisesRegex(ValueError,'unrendered'):validate(self.data)
    def test_bad_clip_or_source_rejected(self):
        for value in (float('nan'),-1,100):
            data=copy.deepcopy(self.data);data['items'][0]['before']['clips'][0]['end']=value
            with self.assertRaises(ValueError):validate(data)
        self.data['items'][0]['before']['clips'][0]['media']='missing'
        with self.assertRaises(ValueError):validate(self.data)
    def test_fingerprint_changes_with_edit_not_only_version_label(self):
        def fingerprint(data):
            page=build(data);raw=page.split('type="application/json">')[1].split('</script>')[0]
            return json.loads(raw)['fingerprint']
        before=fingerprint(self.data)
        self.data['items'][0]['reason']='Changed decision basis'
        self.assertNotEqual(before,fingerprint(self.data))
    def test_transcript_cannot_escape_data_script(self):
        self.data['items'][0]['before']['text']='</script><script>alert(1)</script>'
        self.assertNotIn('</script><script>alert',build(self.data))
    def test_demo_will_not_overwrite_previous_work(self):
        with self.assertRaises(ValueError):create(self.path)

    def test_review_cli_preserves_multilingual_text_under_ascii_locale(self):
        text = 'Cafe\u0301 — English / 日本語 / العربية / 中文 <original>'
        self.data['items'][0]['before']['text'] = text
        manifest = self.path/'multilingual.json'
        manifest.write_bytes(json.dumps(self.data, ensure_ascii=False).encode('utf-8'))
        output = self.path/'multilingual.html'
        env = dict(os.environ, LC_ALL='C', LANG='C', PYTHONUTF8='0', PYTHONCOERCECLOCALE='0')
        result = subprocess.run([sys.executable, str(SCRIPTS/'build_review.py'), str(manifest),
                                 '--output', str(output)], env=env, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        page = output.read_bytes().decode('utf-8')
        payload = json.loads(page.split('type="application/json">')[1].split('</script>')[0])
        self.assertEqual(payload['manifest']['items'][0]['before']['text'], text)

if __name__=='__main__':unittest.main()
