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

    def test_ui_language_preserves_content_and_feedback_identity(self):
        self.data['items'][0]['before']['text'] = '原话不翻译 / Cafe\u0301 / العربية'
        envelopes = []
        for language in ('zh-CN', 'en'):
            page = build(self.data, language=language)
            raw = page.split('type="application/json">')[1].split('</script>')[0]
            envelopes.append(json.loads(raw))
        self.assertEqual(envelopes[0], envelopes[1])
        self.assertEqual(envelopes[1]['manifest'], self.data)
        with self.assertRaises(ValueError):
            build(self.data, language='unknown')

    def test_music_and_level_changes_are_reviewable_in_both_languages(self):
        for change_type in ('music', 'level'):
            item = copy.deepcopy(self.data['items'][0])
            item.update(id=change_type, type=change_type)
            self.data['items'].append(item)
            self.data['expected_change_ids'].append(change_type)

        fingerprints = []
        labels = {
            'zh-CN': {'music': '配乐调整', 'level': '音量调整'},
            'en': {'music': 'Music edits', 'level': 'Level adjustments'},
        }
        for language, translations in labels.items():
            with self.subTest(language=language):
                page = build(self.data, language=language)
                payload = page.split('type="application/json">')[1].split('</script>')[0]
                envelope = json.loads(payload)
                fingerprints.append(envelope['fingerprint'])
                self.assertEqual(envelope['manifest'], self.data)
                for change_type, label in translations.items():
                    self.assertIn(f'<option value="{change_type}">{label}</option>', page)
                    self.assertIn(f"{change_type}:'{label}'", page)
        self.assertEqual(fingerprints[0], fingerprints[1])

    def test_english_demo_keeps_audio_and_change_mapping(self):
        english = create(self.path/'english', language='en')
        self.assertEqual(english['expected_change_ids'], self.data['expected_change_ids'])
        for original, translated in zip(self.data['media'], english['media']):
            self.assertEqual(original['sha256'], translated['sha256'])
            self.assertEqual(original['duration'], translated['duration'])
        for original, translated in zip(self.data['items'], english['items']):
            self.assertEqual(original['id'], translated['id'])
            for side in ('before', 'after'):
                for a, b in zip(original[side]['clips'], translated[side]['clips']):
                    self.assertEqual((a['media'], a['start'], a['end']),
                                     (b['media'], b['start'], b['end']))
        import re
        page = (self.path/'english'/'review.html').read_text(encoding='utf-8')
        self.assertIsNone(re.search(r'[\u3400-\u9fff]', page), 'English demo contains untranslated Chinese UI or fixture text')

if __name__=='__main__':unittest.main()
