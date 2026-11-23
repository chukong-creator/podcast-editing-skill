#!/usr/bin/env python3
"""Build a portable, offline review page. Never modifies audio or applies feedback."""
import argparse
import hashlib
import json
import math
from pathlib import Path

TYPES = {'cut', 'pause', 'filler', 'move', 'intro', 'music', 'level'}

def validate(data):
    for key in ('episode', 'version', 'source_version'):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f'Missing {key}')
    media = data.get('media', [])
    ids = [m.get('id') for m in media]
    if any(not isinstance(i, str) or not i for i in ids) or len(ids) != len(set(ids)):
        raise ValueError('Media IDs must be unique nonempty strings')
    for m in media:
        if not isinstance(m.get('label'), str) or not m['label']:
            raise ValueError('Missing media label')
        digest = m.get('sha256', '')
        if len(digest) != 64 or any(c not in '0123456789abcdef' for c in digest):
            raise ValueError('Each media needs a real lowercase SHA256')
        if not isinstance(m.get('duration'), (int, float)) or not math.isfinite(m['duration']) or m['duration'] <= 0:
            raise ValueError('Invalid media duration')
    durations = {m['id']: m['duration'] for m in media}
    items = data.get('items', [])
    item_ids = [x.get('id') for x in items]
    if not items or any(not isinstance(i, str) or not i for i in item_ids) or len(item_ids) != len(set(item_ids)):
        raise ValueError('Review items need unique nonempty IDs')
    # Compare against an independent edit ledger, not a total inferred from visible cards.
    expected = data.get('expected_change_ids')
    if not isinstance(expected, list) or len(expected) != len(set(expected)) or set(expected) != set(item_ids):
        raise ValueError('Items must cover the complete edit-ledger ID list')
    for item in items:
        if item.get('type') not in TYPES or item.get('execution') not in ('proposal', 'rendered'):
            raise ValueError('Unknown change type or execution state')
        for key in ('title', 'reason', 'risk'):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f'Missing {key} for {item["id"]}')
        clips = list(item.get('junctions', []))
        for side in ('before', 'after'):
            part = item.get(side, {})
            if not all(isinstance(part.get(k), str) and part[k] for k in ('text', 'location')):
                raise ValueError('Each side needs text and location')
            if item['type'] == 'move' and (not isinstance(part.get('order'), list) or len(part['order']) < 2 or not all(isinstance(s,str) for s in part['order'])):
                raise ValueError('Moved segments need both surrounding orders')
            clips.extend(part.get('clips', []))
        for clip in clips:
            start, end = clip.get('start'), clip.get('end')
            if clip.get('media') not in durations or not isinstance(clip.get('label'), str):
                raise ValueError('Unknown media or missing clip label')
            if not all(isinstance(t,(int,float)) and not isinstance(t,bool) and math.isfinite(t) for t in (start,end)) or not 0 <= start < end <= durations[clip['media']]:
                raise ValueError('Clip outside its media')
        if item['execution'] == 'proposal' and (item['after'].get('clips') or item.get('junctions')):
            raise ValueError('An unrendered proposal cannot claim edited playback')
    return data

def build(data, language="zh-CN"):
    if language not in ("zh-CN", "en"):
        raise ValueError("Supported interface languages: zh-CN, en")
    validate(data)
    payload = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)
    fingerprint = hashlib.sha256(payload.encode()).hexdigest()
    envelope = json.dumps({'manifest': data, 'fingerprint': fingerprint}, ensure_ascii=False, allow_nan=False)
    # Script-tag contents are not HTML text nodes: escape closing tags explicitly.
    envelope = envelope.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    template = (Path(__file__).resolve().parents[1] / 'assets' / 'review-page.html').read_text(encoding='utf-8')
    if language == 'en':
        catalog = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'review-ui.en.json').read_text(encoding='utf-8'))
        # Localize the UI before embedding content. Never translate source transcripts.
        for original in catalog:
            if original not in template:
                raise ValueError(f'Stale UI translation key: {original}')
        for original in sorted(catalog, key=len, reverse=True):
            template = template.replace(original, catalog[original])
    return template.replace('__REVIEW_DATA__', envelope)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--language', choices=['zh-CN', 'en'], default='zh-CN')
    args = parser.parse_args()
    try:
        rendered = build(json.loads(args.manifest.read_text(encoding='utf-8')), language=args.language)
        # Exclusive create keeps earlier review snapshots and decisions recoverable.
        with args.output.open('x', encoding='utf-8') as f:
            f.write(rendered)
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(1, f'Review page not created: {error}\n')

if __name__ == '__main__':
    main()
