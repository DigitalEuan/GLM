#!/usr/bin/env python3
"""Step 36: exact rolling storage and literal-cost accounting.

The byte contract is explicit:
* raw packed-address storage: 3 bytes per address;
* a candidate hit: one rank byte (0..255);
* a miss: either the 3-byte literal payload alone (minimum payload view), or
  one escape byte plus the 3-byte literal (explicit-token view);
* metadata is reported separately, not hidden in a compression ratio.

Relation and global-frequency candidates are trained only on each stream prefix
before the evaluated block. Channels, rows, and raster streams are independent.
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

from PIL import Image

FORMAT = 'C3R5-STEP36-ROLLING-STORAGE-LITERAL-COST-JSON'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256
ADDRESS_BYTES = 3
RANK_BYTES = 1
ESCAPE_BYTES = 1


def audio_address(sample: int) -> int:
    shifted = sample + 32768
    return (shifted >> 8) << 8 | (shifted & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def ordered(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def method_cost(name: str, candidates_for_previous: dict[int, list[int]], global_candidates: list[int], addresses: list[int], train_end: int, test_end: int) -> dict[str, object]:
    hits = misses = rank_sum = 0
    transitions = test_end - train_end
    for position in range(train_end, test_end):
        previous, actual = addresses[position - 1], addresses[position]
        candidates = global_candidates if name == 'global_frequency' else candidates_for_previous.get(previous, [])
        if actual in candidates:
            hits += 1
            rank_sum += candidates.index(actual) + 1
        else:
            misses += 1
    raw_bytes = transitions * ADDRESS_BYTES
    minimum_payload_bytes = hits * RANK_BYTES + misses * ADDRESS_BYTES
    explicit_token_bytes = hits * RANK_BYTES + misses * (ESCAPE_BYTES + ADDRESS_BYTES)
    return {
        'transitions': transitions,
        'candidate_hits': fraction(hits, transitions),
        'literal_or_escape': fraction(misses, transitions),
        'weighted_rank': fraction(rank_sum, hits),
        'raw_address_payload_bytes': raw_bytes,
        'rank_token_bytes': hits * RANK_BYTES,
        'literal_payload_bytes_minimum_view': misses * ADDRESS_BYTES,
        'explicit_escape_literal_bytes': misses * (ESCAPE_BYTES + ADDRESS_BYTES),
        'encoded_payload_bytes_minimum_view': minimum_payload_bytes,
        'encoded_payload_bytes_explicit_token_view': explicit_token_bytes,
        'minimum_view_payload_delta_vs_raw_bytes': raw_bytes - minimum_payload_bytes,
        'explicit_token_view_payload_delta_vs_raw_bytes': raw_bytes - explicit_token_bytes,
    }


def block_cost(stream: dict[str, object], train_end: int, test_end: int) -> dict[str, object]:
    addresses = stream['addresses']
    global_counts = Counter(addresses[:train_end])
    successor_counts: dict[int, Counter[int]] = defaultdict(Counter)
    for previous, current in zip(addresses[:train_end], addresses[1:train_end]):
        successor_counts[previous][current] += 1
    relation_candidates = {previous: ordered(counter) for previous, counter in successor_counts.items()}
    global_candidates = ordered(global_counts)
    relation_edge_types = sum(len(counter) for counter in successor_counts.values())
    metadata = {
        'training_unique_address_count': len(global_counts),
        'training_predecessor_context_count': len(successor_counts),
        'training_relation_edge_type_count': relation_edge_types,
        'global_frequency_table_bytes': len(global_counts) * (ADDRESS_BYTES + 4),
        'relation_table_bytes': relation_edge_types * (ADDRESS_BYTES + ADDRESS_BYTES + 4),
        'metadata_byte_contract': {'address_bytes': ADDRESS_BYTES, 'frequency_count_bytes': 4, 'relation_previous_bytes': ADDRESS_BYTES, 'relation_target_bytes': ADDRESS_BYTES, 'relation_count_bytes': 4},
    }
    return {
        'train_prefix_length': train_end,
        'test_block_start_position': train_end,
        'test_block_end_exclusive': test_end,
        'checkpoint': None,
        'relation': method_cost('relation', relation_candidates, global_candidates, addresses, train_end, test_end),
        'global_frequency': method_cost('global_frequency', relation_candidates, global_candidates, addresses, train_end, test_end),
        'metadata': metadata,
    }


def aggregate(streams: list[dict[str, object]]) -> list[dict[str, object]]:
    results = []
    for checkpoint_index in range(1, CHECKPOINT_DENOMINATOR):
        blocks = []
        for stream in streams:
            p = points(len(stream['addresses']))
            train_end, test_end = p[checkpoint_index], p[checkpoint_index + 1]
            if test_end > train_end:
                block = block_cost(stream, train_end, test_end)
                block['checkpoint'] = fraction(checkpoint_index, CHECKPOINT_DENOMINATOR)
                block['next_checkpoint'] = fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR)
                blocks.append(block)
        out = {'checkpoint': fraction(checkpoint_index, CHECKPOINT_DENOMINATOR), 'next_checkpoint': fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR), 'streams_evaluated': len(blocks), 'methods': {}, 'metadata': Counter()}
        for method in ('relation', 'global_frequency'):
            totals = Counter()
            denominators = Counter()
            for block in blocks:
                metrics = block[method]
                for key, value in metrics.items():
                    if isinstance(value, int):
                        totals[key] += value
                    elif isinstance(value, dict) and set(value) == {'numerator', 'denominator'}:
                        totals[key + '_numerator'] += value['numerator']
                        totals[key + '_denominator'] += value['denominator']
            summary = {}
            for key in ('transitions', 'raw_address_payload_bytes', 'rank_token_bytes', 'literal_payload_bytes_minimum_view', 'explicit_escape_literal_bytes', 'encoded_payload_bytes_minimum_view', 'encoded_payload_bytes_explicit_token_view', 'minimum_view_payload_delta_vs_raw_bytes', 'explicit_token_view_payload_delta_vs_raw_bytes'):
                summary[key] = totals[key]
            for key in ('candidate_hits', 'literal_or_escape', 'weighted_rank'):
                summary[key] = fraction(totals[key + '_numerator'], totals[key + '_denominator'])
            out['methods'][method] = summary
        metadata_totals = Counter()
        for block in blocks:
            for key in ('training_unique_address_count', 'training_predecessor_context_count', 'training_relation_edge_type_count', 'global_frequency_table_bytes', 'relation_table_bytes'):
                metadata_totals[key] += block['metadata'][key]
        out['metadata'] = dict(metadata_totals)
        results.append(out)
    return results


def make_domain(metadata: dict[str, object], streams: list[dict[str, object]]) -> dict[str, object]:
    total_sites = sum(len(stream['addresses']) for stream in streams)
    return {**metadata, 'stream_count': len(streams), 'total_sites': total_sites, 'raw_exact_storage_bytes': total_sites * ADDRESS_BYTES, 'rolling_blocks': aggregate(streams)}


def images(paths: list[Path]) -> list[dict[str, object]]:
    output = []
    for path in paths:
        with Image.open(path) as image:
            image = image.convert('RGB')
            width = 256
            height = round(image.height * width / image.width)
            image = image.resize((width, height), Image.Resampling.LANCZOS)
            raw = image.tobytes()
        addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
        output.append(make_domain({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'sample': {'width': width, 'height': height}}, [{'id': 'raster', 'addresses': addresses, 'native': addresses}]))
    return output


def audio(path: Path, max_frames: int) -> dict[str, object]:
    with wave.open(str(path), 'rb') as wav:
        channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if width != 2 or wav.getcomptype() != 'NONE':
            raise ValueError('expected PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    samples = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    streams = []
    for channel in range(channels):
        native = samples[channel::channels]
        addresses = [audio_address(value) for value in native]
        if any(audio_sample(address) != value for address, value in zip(addresses, native)):
            raise AssertionError('audio mapping failed')
        streams.append({'id': f'channel_{channel}', 'addresses': addresses, 'native': native})
    return make_domain({'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}}, streams)


def puzzles(path: Path) -> dict[str, object]:
    rows, values = [], set()
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            sequence = [int(value) for value in ast.literal_eval(row['starting_values'])] + [int(value) for value in ast.literal_eval(row['targets'])]
            rows.append(sequence)
            values.update(sequence)
            values.add(int(row['value_limit']))
    ordered_values = sorted(values)
    codebook = {value: ordinal for ordinal, value in enumerate(ordered_values)}
    streams = [{'id': f'row_{i}', 'addresses': [codebook[value] for value in sequence], 'native': sequence} for i, sequence in enumerate(rows)]
    return make_domain({'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': all(ordered_values[address] == value for stream in streams for address, value in zip(stream['addresses'], stream['native'])), 'rows': len(rows), 'unique_exact_values': len(values)}, streams)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = images([path.resolve() for path in args.images])
    domains.append(audio(args.audio.resolve(), args.max_audio_frames))
    domains.append(puzzles(args.puzzles.resolve()))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'checkpoint_denominator': CHECKPOINT_DENOMINATOR, 'candidate_limit': MAX_CANDIDATES, 'block_protocol': 'prefix frozen before each half-open block; no within-block updates', 'storage_contract': {'raw_address': '3 bytes per packed RGB address', 'candidate_hit': '1 rank byte', 'minimum_literal_view': '3 literal bytes on miss; escape marker excluded', 'explicit_token_view': '1 escape byte plus 3 literal bytes on miss', 'metadata_separate': True}, 'stream_boundaries': 'channels, rows, and rasters never joined'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'raw_bytes': d['raw_exact_storage_bytes'], 'blocks': len(d['rolling_blocks'])} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
