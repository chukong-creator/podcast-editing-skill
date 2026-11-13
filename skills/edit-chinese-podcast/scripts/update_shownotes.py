"""Replace only reviewed chapter timestamps, bound to an unchanged target audio."""
import argparse
import hashlib
import json
import math
import re
import subprocess
from pathlib import Path

LINE = re.compile(r'^(?P<time>\d{2,}:\d{2}(?::\d{2})?)(?P<gap>[ \t]+)(?P<title>[^\r\n]+)', re.M)


def digest(path):
    result = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def timestamp(seconds):
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    return f'{h:02d}:{m:02d}:{s:02d}' if h else f'{m:02d}:{s:02d}'


def rewrite(text, chapters, duration):
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError('Invalid duration')
    matches = list(LINE.finditer(text))
    if not chapters or len(matches) != len(chapters):
        raise ValueError('Chapter count mismatch')
    titles = [c['title'] for c in chapters]
    if len(set(titles)) != len(titles) or titles != [m['title'] for m in matches]:
        raise ValueError('Titles differ, repeat or are out of order')
    previous = -1
    for row in chapters:
        t = row['seconds']
        if type(t) not in (int, float) or not math.isfinite(t) or not previous < t < duration:
            raise ValueError('Times must be increasing and within the final audio')
        if row.get('verified') is not True or not isinstance(row.get('evidence'), str) or not row['evidence'].strip():
            raise ValueError('Unverified chapter; do not promote a waveform guess automatically')
        previous = t
    rendered = [timestamp(c['seconds']) for c in chapters]
    if len(set(rendered)) != len(rendered):
        raise ValueError('Chapters collide after rounding to seconds')
    output = text
    for match, replacement in reversed(list(zip(matches, rendered))):
        output = output[:match.start('time')] + replacement + output[match.end('time'):]
    strip = lambda s: LINE.sub(lambda m: m['gap'] + m['title'], s)
    if strip(output) != strip(text):
        raise AssertionError('Unexpected non-timestamp change')
    return output


def update_file(input_path, output_path, audio_path, manifest):
    paths = [Path(p).resolve() for p in (input_path, output_path, audio_path)]
    if len(set(paths)) != 3:
        raise ValueError('Input, output and audio paths must differ')
    if digest(audio_path) != manifest['target_sha256']:
        raise ValueError('Target audio changed or wrong version selected')
    duration = float(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
        'default=noprint_wrappers=1:nokey=1', str(audio_path)], text=True))
    expected = manifest['duration_seconds']
    if type(expected) not in (int, float) or not math.isfinite(expected) or abs(duration - expected) > .05:
        raise ValueError('Measured duration does not match reviewed target')
    original = Path(input_path).read_bytes().decode('utf-8')
    result = rewrite(original, manifest['chapters'], duration)
    if digest(audio_path) != manifest['target_sha256']:
        raise ValueError('Target changed during update')
    with Path(output_path).open('xb') as handle:
        handle.write(result.encode('utf-8'))
    return {'chapters': len(manifest['chapters']), 'only_timestamps_changed': True,
            'target_sha256': manifest['target_sha256']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--audio', type=Path, required=True)
    p.add_argument('--manifest', type=Path, required=True)
    a = p.parse_args()
    print(json.dumps(update_file(a.input, a.output, a.audio, json.loads(a.manifest.read_text(encoding='utf-8')))))


if __name__ == '__main__':
    main()
