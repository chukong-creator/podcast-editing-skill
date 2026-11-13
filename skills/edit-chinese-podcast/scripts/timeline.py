"""Compile reviewed, source-sample edits. Does not decide which speech to cut."""
import argparse
import json
import re
from pathlib import Path


def integer(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f'{name} must be a nonnegative integer')
    return value


def interval(row, frames):
    a = integer(row['start_sample'], 'start_sample')
    b = integer(row['end_sample'], 'end_sample')
    if not 0 <= a < b <= frames:
        raise ValueError(f'Invalid interval: {a}:{b}')
    return a, b


def compile_plan(plan):
    source = plan['source']
    rate = integer(source['sample_rate'], 'sample_rate')
    frames = integer(source['frames'], 'frames')
    if not rate or not frames or not re.fullmatch(r'[0-9a-f]{64}', source['sha256']):
        raise ValueError('Source must have a rate, decoded frame count and SHA256')
    base = plan.get('base_cuts', [])
    candidates = plan.get('cuts', [])
    ids = [r['id'] for r in base + candidates]
    if any(not isinstance(i, str) or not i.strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError('Edit IDs must be unique nonempty strings')
    disabled = plan.get('disabled_base_ids', {})
    if not isinstance(disabled, dict) or not set(disabled) <= {r['id'] for r in base}:
        raise ValueError('Unknown base edit to restore')
    if any(not isinstance(v, str) or not v.strip() for v in disabled.values()):
        raise ValueError('Each restoration needs a reason')
    active = []
    for row in base:
        a, b = interval(row, frames)
        if row['id'] not in disabled:
            active.append((a, b, row['id']))
    for row in candidates:
        a, b = interval(row, frames)
        if row['decision'] not in ('apply', 'keep', 'review'):
            raise ValueError('Decision must be apply, keep or review')
        if row['decision'] != 'apply':
            continue
        if (row.get('context_checked') is not True or row.get('boundary_checked') is not True
                or not isinstance(row.get('reason'), str) or not row['reason'].strip()):
            raise ValueError(f"Missing review evidence: {row['id']}")
        active.append((a, b, row['id']))
    protected = [interval(r, frames) for r in plan.get('protected_ranges', [])]
    for a, b, ident in active:
        if any(max(a, p) < min(b, q) for p, q in protected):
            raise ValueError(f'Edit intersects a protected range: {ident}')
    cuts = []
    for a, b, ident in sorted(active):
        if cuts and a <= cuts[-1]['end_sample']:
            cuts[-1]['end_sample'] = max(b, cuts[-1]['end_sample'])
            cuts[-1]['edit_ids'].append(ident)
        else:
            cuts.append({'start_sample': a, 'end_sample': b, 'edit_ids': [ident]})
    keeps, src, dst = [], 0, 0
    for cut in cuts:
        a, b = cut['start_sample'], cut['end_sample']
        if src < a:
            keeps.append({'source_start': src, 'source_end': a, 'output_start': dst,
                          'output_end': dst + a - src})
            dst += a - src
        cut['output_join'] = dst
        src = b
    if src < frames:
        keeps.append({'source_start': src, 'source_end': frames, 'output_start': dst,
                      'output_end': dst + frames - src})
        dst += frames - src
    if not dst:
        raise ValueError('Refusing an empty episode')
    return {'source': source, 'unit': 'samples', 'cuts': cuts, 'keeps': keeps,
            'output_frames': dst, 'removed_frames': frames - dst,
            'restorations': disabled, 'pending_ids': [r['id'] for r in candidates if r['decision'] == 'review']}


def source_to_output(compiled, sample):
    integer(sample, 'sample')
    if sample > compiled['source']['frames']:
        raise ValueError('Source position outside audio')
    if sample == compiled['source']['frames']:
        return {'status': 'end', 'sample': compiled['output_frames']}
    for cut in compiled['cuts']:
        if cut['start_sample'] <= sample < cut['end_sample']:
            return {'status': 'deleted', 'sample': cut['output_join'], 'edit_ids': cut['edit_ids']}
    for keep in compiled['keeps']:
        if keep['source_start'] <= sample < keep['source_end']:
            return {'status': 'retained', 'sample': keep['output_start'] + sample - keep['source_start']}
    raise ValueError('Incomplete timeline')


def output_to_source(compiled, sample):
    integer(sample, 'sample')
    if sample > compiled['output_frames']:
        raise ValueError('Output position outside audio')
    if sample == compiled['output_frames']:
        return {'sample': compiled['source']['frames'], 'status': 'end'}
    for keep in compiled['keeps']:
        if keep['output_start'] <= sample < keep['output_end']:
            return {'sample': keep['source_start'] + sample - keep['output_start'],
                    'status': 'join' if any(c['output_join'] == sample for c in compiled['cuts']) else 'retained'}
    raise ValueError('Incomplete timeline')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = compile_plan(json.loads(args.plan.read_text(encoding='utf-8')))
    with args.output.open('x', encoding='utf-8') as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
    print(json.dumps({'output_frames': result['output_frames'], 'pending': len(result['pending_ids'])}))


if __name__ == '__main__':
    main()
