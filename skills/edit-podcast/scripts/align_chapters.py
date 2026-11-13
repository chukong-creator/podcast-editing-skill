"""Propose waveform locations; never certifies chapter meaning or writes shownotes."""
import argparse
import json
import math
import subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter, correlate, sosfilt
from update_shownotes import digest

RATE = 2000


def decode(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1',
                                   '-ar', str(RATE), '-f', 'f32le', '-'])
    samples = np.frombuffer(raw, dtype=np.float32)
    filt = butter(3, [150, 850], fs=RATE, btype='bandpass', output='sos')
    return sosfilt(filt, samples).astype(np.float32)


def locate(query, target, start, end, rate=RATE, alternatives=3):
    if not (0 <= start < end <= len(target) / rate):
        raise ValueError('Search bounds outside target audio')
    lo, hi = round(start * rate), round(end * rate)
    window = target[lo:hi]
    if len(query) < 2 or len(window) < len(query):
        raise ValueError('Query does not fit the search window')
    power = float(np.dot(query.astype(float), query.astype(float)))
    if power <= 1e-12:
        return []
    energy = np.r_[0., np.cumsum(window.astype(float) ** 2)]
    denominator = np.sqrt(np.maximum(energy[len(query):] - energy[:-len(query)], 1e-20) * power)
    scores = correlate(window, query, mode='valid', method='fft') / denominator
    results = []
    radius = max(len(query), round(2 * rate))
    for _ in range(alternatives):
        i = int(np.argmax(scores))
        if not np.isfinite(scores[i]) or scores[i] <= 0:
            break
        results.append({'anchor_seconds': (lo + i) / rate, 'correlation': float(scores[i])})
        scores[max(0, i - radius):min(len(scores), i + radius + 1)] = -np.inf
    return results


def propose(reference, target, chapter, rate=RATE):
    t = chapter['reference_seconds']
    start, end = chapter['search_start'], chapter['search_end']
    if any(type(v) not in (int, float) or not math.isfinite(v) for v in (t, start, end)) or t < 0:
        raise ValueError('Invalid chapter location')
    matches = []
    for offset in [0, 4, 9]:
        a = round((t + offset) * rate)
        b = a + 4 * rate
        if b > len(reference):
            continue
        candidates = locate(reference[a:b], target, start, end, rate)
        for c in candidates:
            c['proposed_chapter_seconds'] = c['anchor_seconds'] - offset
        matches.append({'offset': offset, 'candidates': candidates})
    best = [m['candidates'][0]['proposed_chapter_seconds'] for m in matches if m['candidates']]
    spread = max(best) - min(best) if len(best) >= 2 else None
    return {'title': chapter['title'], 'reference_seconds': t, 'search_bounds': [start, end],
            'matches': matches, 'top_match_spread_seconds': spread, 'verified': False,
            'note': 'Review competing matches, edits inside each window, and the complete spoken start in the final audio.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reference', type=Path, required=True)
    p.add_argument('--target', type=Path, required=True)
    p.add_argument('--chapters', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or a.output.resolve() in {a.reference.resolve(), a.target.resolve(), a.chapters.resolve()}:
        raise ValueError('Output must be a new, separate file')
    ref_hash, target_hash = digest(a.reference), digest(a.target)
    reference, target = decode(a.reference), decode(a.target)
    chapters = json.loads(a.chapters.read_text(encoding='utf-8'))
    result = {'reference_sha256': ref_hash, 'target_sha256': target_hash,
              'decoded_duration_seconds': len(target) / RATE,
              'chapters': [propose(reference, target, c) for c in chapters]}
    if digest(a.reference) != ref_hash or digest(a.target) != target_hash:
        raise ValueError('Audio changed during analysis')
    with a.output.open('x', encoding='utf-8') as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
    print(json.dumps({'proposals': len(result['chapters']), 'verified': False}))


if __name__ == '__main__':
    main()
