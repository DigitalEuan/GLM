#!/usr/bin/env python3
"""Step 41: reversible read perspectives for broader cross-domain utility.

The original data are not discarded or silently redefined. Each perspective
has an explicit inverse and is compared with the original address view under
the same stream boundaries and rolling checkpoints.

Audio perspective: first PCM16 sample is absolute; later values are exact
sample deltas, shifted by 65,535 into a nonnegative 24-bit address.
Puzzle perspective: first value in each row is its exact ordinal address; later
values are exact row-local integer gaps shifted by the observed global minimum
gap. The gap shift is metadata, not a semantic claim.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import wave
from collections import Counter, defaultdict
from pathlib import Path

FORMAT = 'C3R5-STEP41-REVERSIBLE-READ-PERSPECTIVES-JSON'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256
AUDIO_DELTA_OFFSET = 65535
ADDRESS_LIMIT = 1 << 24


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def ceil_div(numerator: int, denominator: int) -> int:
    return (numerator + denominator - 1) // denominator


def points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def ordered(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def relation(addresses: list[int], train_end: int) -> dict[int, Counter[int]]:
    result: dict[int, Counter[int]] = defaultdict(Counter)
    for previous, current in zip(addresses[:train_end], addresses[1:train_end]):
        result[previous][current] += 1
    return result


def metrics_for_stream(addresses: list[int]) -> list[dict[str, object]]:
    output = []
    for checkpoint in range(1, CHECKPOINT_DENOMINATOR):
        p = points(len(addresses))
        train_end, test_end = p[checkpoint], p[checkpoint + 1]
        rel = relation(addresses, train_end)
        rel_candidates = {previous: ordered(targets) for previous, targets in rel.items()}
        global_candidates = ordered(Counter(addresses[:train_end]))
        totals = Counter()
        transitions = test_end - train_end
        for position in range(train_end, test_end):
            previous, actual = addresses[position - 1], addresses[position]
            relation_list = rel_candidates.get(previous, [])
            totals['relation_hits'] += actual in relation_list
            totals['relation_contexts'] += previous in rel_candidates
            totals['global_hits'] += actual in global_candidates
        raw_bytes = transitions * 3
        relation_minimum = totals['relation_hits'] + (transitions - totals['relation_hits']) * 3
        global_minimum = totals['global_hits'] + (transitions - totals['global_hits']) * 3
        bitmap_bytes = ceil_div(transitions, 8)
        relation_bitmap = relation_minimum + bitmap_bytes
        global_bitmap = global_minimum + bitmap_bytes
        assert relation_minimum <= raw_bytes and global_minimum <= raw_bytes
        output.append({'checkpoint': fraction(checkpoint, CHECKPOINT_DENOMINATOR), 'next_checkpoint': fraction(checkpoint + 1, CHECKPOINT_DENOMINATOR), 'transitions': transitions, 'raw_address_payload_bytes': raw_bytes, 'bitmap_bytes': bitmap_bytes, 'relation_hits': fraction(totals['relation_hits'], transitions), 'relation_context_coverage': fraction(totals['relation_contexts'], transitions), 'global_frequency_hits': fraction(totals['global_hits'], transitions), 'relation_minimum_payload_bytes': relation_minimum, 'relation_bitmap_payload_bytes': relation_bitmap, 'global_frequency_minimum_payload_bytes': global_minimum, 'global_frequency_bitmap_payload_bytes': global_bitmap, 'relation_bitmap_delta_vs_raw_bytes': raw_bytes - relation_bitmap, 'global_frequency_bitmap_delta_vs_raw_bytes': raw_bytes - global_bitmap})
    return output


def aggregate(streams: list[dict[str, object]]) -> list[dict[str, object]]:
    results = []
    for checkpoint_index in range(7):
        rows = [stream['metrics'][checkpoint_index] for stream in streams]
        totals = Counter()
        for row in rows:
            totals['transitions'] += row['transitions']
            for key in ('raw_address_payload_bytes', 'bitmap_bytes', 'relation_minimum_payload_bytes', 'relation_bitmap_payload_bytes', 'global_frequency_minimum_payload_bytes', 'global_frequency_bitmap_payload_bytes', 'relation_bitmap_delta_vs_raw_bytes', 'global_frequency_bitmap_delta_vs_raw_bytes'):
                totals[key] += row[key]
            for key in ('relation_hits', 'relation_context_coverage', 'global_frequency_hits'):
                totals[key + '_numerator'] += row[key]['numerator']
                totals[key + '_denominator'] += row[key]['denominator']
        metrics = {key: fraction(totals[key + '_numerator'], totals[key + '_denominator']) for key in ('relation_hits', 'relation_context_coverage', 'global_frequency_hits')}
        metrics.update({key: totals[key] for key in ('raw_address_payload_bytes', 'bitmap_bytes', 'relation_minimum_payload_bytes', 'relation_bitmap_payload_bytes', 'global_frequency_minimum_payload_bytes', 'global_frequency_bitmap_payload_bytes', 'relation_bitmap_delta_vs_raw_bytes', 'global_frequency_bitmap_delta_vs_raw_bytes')})
        results.append({'checkpoint': fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR), 'next_checkpoint': fraction(checkpoint_index + 2, CHECKPOINT_DENOMINATOR), 'streams_evaluated': len(rows), 'metrics': metrics})
    return results


def address_view(streams: list[dict[str, object]], name: str, mapping: dict[str, object]) -> dict[str, object]:
    with_metrics = [{**stream, 'metrics': metrics_for_stream(stream['addresses'])} for stream in streams]
    return {'name': name, 'mapping': mapping, 'streams': [{'id': stream['id'], 'length': len(stream['addresses']), 'metrics': stream['metrics']} for stream in with_metrics], 'rolling_aggregate': aggregate(with_metrics)}


def audio_views(path: Path, max_frames: int) -> dict[str, object]:
    with wave.open(str(path), 'rb') as wav:
        channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if width != 2 or wav.getcomptype() != 'NONE':
            raise ValueError('expected uncompressed PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    samples = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    baseline_streams, delta_streams = [], []
    for channel in range(channels):
        native = samples[channel::channels]
        baseline = [(value + 32768) for value in native]
        deltas = [native[0] + 32768]
        deltas.extend((current - previous) + AUDIO_DELTA_OFFSET for previous, current in zip(native, native[1:]))
        assert all(0 <= value < ADDRESS_LIMIT for value in baseline + deltas)
        recovered = [deltas[0] - 32768]
        recovered.extend(recovered[-1] + (code - AUDIO_DELTA_OFFSET) for code in deltas[1:])
        assert recovered == native
        baseline_streams.append({'id': f'channel_{channel}', 'addresses': baseline})
        delta_streams.append({'id': f'channel_{channel}', 'addresses': deltas})
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}, 'views': [address_view(baseline_streams, 'absolute_sample_address', {'kind': 'sample_plus_32768'}), address_view(delta_streams, 'temporal_delta_address', {'kind': 'first_absolute_then_delta_plus_offset', 'delta_offset': AUDIO_DELTA_OFFSET})]}


def puzzle_views(path: Path, max_rows: int | None) -> dict[str, object]:
    rows, values = [], set()
    with path.open(newline='') as handle:
        for row_index, row in enumerate(csv.DictReader(handle)):
            if max_rows is not None and row_index >= max_rows:
                break
            sequence = [int(value) for value in ast.literal_eval(row['starting_values'])] + [int(value) for value in ast.literal_eval(row['targets'])]
            rows.append(sequence)
            values.update(sequence)
    ordered_values = sorted(values)
    value_to_ordinal = {value: ordinal for ordinal, value in enumerate(ordered_values)}
    gap_values = [current - previous for sequence in rows for previous, current in zip(sequence, sequence[1:])]
    ordered_gaps = sorted(set(gap_values))
    gap_to_ordinal = {gap: ordinal for ordinal, gap in enumerate(ordered_gaps)}
    baseline_streams, gap_streams = [], []
    for index, sequence in enumerate(rows):
        baseline = [value_to_ordinal[value] for value in sequence]
        gaps = [baseline[0]] + [gap_to_ordinal[current - previous] for previous, current in zip(sequence, sequence[1:])]
        recovered = [ordered_values[gaps[0]]]
        recovered.extend(recovered[-1] + ordered_gaps[code] for code in gaps[1:])
        assert recovered == sequence
        baseline_streams.append({'id': f'row_{index}', 'addresses': baseline})
        gap_streams.append({'id': f'row_{index}', 'addresses': gaps})
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': True, 'rows_count': len(rows), 'unique_exact_values': len(values), 'views': [address_view(baseline_streams, 'ordinal_value_address', {'kind': 'sorted_exact_value_ordinal'}), address_view(gap_streams, 'row_local_gap_address', {'kind': 'first_ordinal_then_sorted_exact_gap_ordinal', 'unique_gap_count': len(ordered_gaps), 'gap_min': min(ordered_gaps), 'gap_max': max(ordered_gaps)})]}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--max-puzzle-rows', type=int, default=None)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = [audio_views(args.audio.resolve(), args.max_audio_frames), puzzle_views(args.puzzles.resolve(), args.max_puzzle_rows)]
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'checkpoint_denominator': CHECKPOINT_DENOMINATOR, 'candidate_limit': MAX_CANDIDATES, 'perspective_rule': 'a perspective must include an exact inverse and preserve channel/row boundaries', 'semantic_caution': 'a relation gain belongs to the declared representation; it is not automatically a gain in the original domain'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain['mapping_roundtrip'] for domain in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'views': [v['name'] for v in d['views']]} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
