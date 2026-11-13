import shutil
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/edit-podcast/scripts'))
from timeline import compile_plan, source_to_output, output_to_source
from update_shownotes import rewrite, update_file, digest
import numpy as np
from align_chapters import locate, propose


def plan():
    return {'source': {'sha256': 'a' * 64, 'sample_rate': 100, 'frames': 1000},
            'base_cuts': [{'id': 'B', 'start_sample': 100, 'end_sample': 200}],
            'cuts': [{'id': 'F', 'start_sample': 180, 'end_sample': 250, 'decision': 'apply',
                      'context_checked': True, 'boundary_checked': True, 'reason': 'Reviewed restart'}]}


def chapters():
    return [{'title': '甲：真正的观点？', 'seconds': 1.2, 'verified': True, 'evidence': 'Checked full clause'},
            {'title': '乙“保留原话”', 'seconds': 4.4, 'verified': True, 'evidence': 'Checked full clause'}]


class TimelineTests(unittest.TestCase):
    def test_overlap_not_double_counted_and_reversible_mapping(self):
        c = compile_plan(plan())
        self.assertEqual(c['removed_frames'], 150)
        self.assertEqual(c['output_frames'], 850)
        self.assertEqual(c['cuts'][0]['edit_ids'], ['B', 'F'])
        for source in [0, 99, 250, 251, 999]:
            mapped = source_to_output(c, source)
            self.assertEqual(output_to_source(c, mapped['sample'])['sample'], source)
        self.assertEqual(source_to_output(c, 240)['status'], 'deleted')
        self.assertEqual(output_to_source(c, 100), {'sample': 250, 'status': 'join'})

    def test_restore_one_record_does_not_restore_overlap_from_another(self):
        p = plan(); p['disabled_base_ids'] = {'B': 'Local repair authorized in this task'}
        c = compile_plan(p)
        self.assertEqual(c['removed_frames'], 70)
        self.assertEqual(source_to_output(c, 150)['status'], 'retained')
        self.assertEqual(source_to_output(c, 190)['status'], 'deleted')

    def test_protected_range_rejects_active_cut(self):
        p = plan(); p['protected_ranges'] = [{'start_sample': 220, 'end_sample': 230}]
        with self.assertRaises(ValueError): compile_plan(p)

    def test_pending_candidate_is_not_applied(self):
        p = plan(); p['cuts'][0]['decision'] = 'review'
        c = compile_plan(p)
        self.assertEqual(c['removed_frames'], 100)
        self.assertEqual(c['pending_ids'], ['F'])

    def test_missing_boundary_evidence_rejected(self):
        p = plan(); p['cuts'][0]['boundary_checked'] = False
        with self.assertRaises(ValueError): compile_plan(p)

    def test_unknown_restore_id_rejected(self):
        p = plan(); p['disabled_base_ids'] = {'absent': 'repair'}
        with self.assertRaises(ValueError): compile_plan(p)

    def test_fractional_or_outside_samples_rejected(self):
        for a, b in [(1.5, 200), (50, 1001), (200, 100), (True, 200)]:
            p = plan(); p['cuts'][0].update(start_sample=a, end_sample=b)
            with self.assertRaises(ValueError): compile_plan(p)

    def test_empty_audio_rejected(self):
        p = plan(); p['cuts'][0].update(start_sample=0, end_sample=1000)
        with self.assertRaises(ValueError): compile_plan(p)


class ShownotesTests(unittest.TestCase):
    text = '# 保持标题\r\n\r\n**第一部分**\r\n00:10\t甲：真正的观点？\r\n\r\n00:20 乙“保留原话”\r\n结尾不变。\r\n'

    def test_only_timestamp_bytes_change_including_newlines(self):
        result = rewrite(self.text, chapters(), 8)
        self.assertEqual(result, self.text.replace('00:10', '00:01').replace('00:20', '00:04'))

    def test_multilingual_titles_preserve_scripts_and_combining_characters(self):
        titles = ['Finding a voice — “you know”', 'Cafe\u0301 : garder l’hésitation',
                  '言葉を探す、その間', 'كيف نحافظ على المعنى؟', '中文 + English：切换语境']
        original = '# Chapters / 章节\r\n' + ''.join(
            f'00:{(i+1)*10:02d}\t{title}\r\n' for i, title in enumerate(titles))
        rows = [{'title': title, 'seconds': i+1.5, 'verified': True,
                 'evidence': 'Synthetic text-preservation fixture, not listening evidence'}
                for i, title in enumerate(titles)]
        expected = '# Chapters / 章节\r\n' + ''.join(
            f'00:{i+1:02d}\t{title}\r\n' for i, title in enumerate(titles))
        self.assertEqual(rewrite(original, rows, 60).encode('utf-8'), expected.encode('utf-8'))

    def test_concurrent_title_change_rejected(self):
        with self.assertRaises(ValueError): rewrite(self.text.replace('观点', '新观点'), chapters(), 8)

    def test_unverified_or_unordered_or_outside_rejected(self):
        variants = []
        c = chapters(); c[0]['verified'] = False; variants.append(c)
        c = chapters(); c[1]['seconds'] = .8; variants.append(c)
        c = chapters(); c[1]['seconds'] = float('nan'); variants.append(c)
        c = chapters(); c[1]['seconds'] = 8; variants.append(c)
        for c in variants:
            with self.assertRaises(ValueError): rewrite(self.text, c, 8)

    def test_rounding_collision_rejected(self):
        c = chapters(); c[1]['seconds'] = 1.8
        with self.assertRaises(ValueError): rewrite(self.text, c, 8)

    @unittest.skipUnless(shutil.which('ffprobe'), 'ffprobe required')
    def test_real_audio_hash_and_actual_duration_and_nonoverwrite(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); audio = d / 'final.wav'; note = d / 'notes.md'; output = d / 'new.md'
            with wave.open(str(audio), 'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
                w.writeframes(np.zeros(64000, dtype='<i2').tobytes())
            note.write_bytes(self.text.encode('utf-8'))
            manifest = {'target_sha256': digest(audio), 'duration_seconds': 8, 'chapters': chapters()}
            original = audio.read_bytes()
            self.assertEqual(update_file(note, output, audio, manifest)['chapters'], 2)
            self.assertEqual(audio.read_bytes(), original)
            self.assertEqual(note.read_bytes(), self.text.encode('utf-8'))
            with self.assertRaises(FileExistsError): update_file(note, output, audio, manifest)
            wrong = dict(manifest, target_sha256='0' * 64)
            with self.assertRaises(ValueError): update_file(note, d / 'wrong.md', audio, wrong)
            wrong = dict(manifest, duration_seconds=7)
            with self.assertRaises(ValueError): update_file(note, d / 'duration.md', audio, wrong)
            self.assertFalse((d / 'wrong.md').exists())
            self.assertFalse((d / 'duration.md').exists())


class AlignmentTests(unittest.TestCase):
    def test_repeated_intro_exposed_and_body_bounds_disambiguate(self):
        rng = np.random.default_rng(42); q = rng.normal(size=500)
        target = rng.normal(scale=.001, size=6000)
        target[200:700] = q; target[4000:4500] = q
        hits = locate(q, target, 0, 60, rate=100)
        self.assertTrue({2., 40.} <= {h['anchor_seconds'] for h in hits})
        body = locate(q, target, 20, 60, rate=100)
        self.assertEqual(body[0]['anchor_seconds'], 40.)

    def test_edit_between_anchors_is_not_hidden_by_global_offset(self):
        rng = np.random.default_rng(17); ref = rng.normal(size=4000).astype(np.float32)
        target = np.concatenate([ref[:1500], ref[1700:]])
        c = {'title': '示例', 'reference_seconds': 10, 'search_start': 0, 'search_end': 38}
        result = propose(ref, target, c, rate=100)
        self.assertFalse(result['verified'])
        self.assertGreater(result['top_match_spread_seconds'], 1)

    def test_silent_query_and_invalid_search_rejected(self):
        self.assertEqual(locate(np.zeros(100), np.zeros(1000), 0, 10, rate=100), [])
        with self.assertRaises(ValueError): locate(np.ones(100), np.ones(1000), 9, 12, rate=100)


if __name__ == '__main__':
    unittest.main()
