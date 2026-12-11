#!/usr/bin/env python3
"""Step 32: certificate-backed metric-vector retrieval across real domains.

RGB retrieval uses the existing conservative certificate engine. Native audio
and puzzle metrics use exact exhaustive scans of the full training palette for
a deterministic bounded sample of held-out transitions; their certificate state
is therefore explicitly exact_exhaustive. Relation and global-frequency
baselines are trained only on the causal prefix. Separate streams are never
joined.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import resource
import time
import wave
from collections import Counter, defaultdict
from pathlib import Path

import tct_phase5_rgb_bins as rgb
import tct_phase5_rgb_retrieval_certificate as certificate

MAX_CANDIDATES = 256
QUERY_LIMIT = 256
FORMAT = 'C3R5-STEP32-CERTIFICATE-METRIC-RETRIEVAL-JSON'


def stream_hash(addresses: list[int], native_values: list[int]) -> str:
    payload = b''.join(address.to_bytes(3, 'big') for address in addresses)
    native_payload = b''.join(value.to_bytes(4, 'little', signed=True) for value in native_values)
    return hashlib.sha256(payload + native_payload).hexdigest()


def audio_address(sample: int) -> int:
    shifted = sample + 32768
    return (shifted >> 8) << 8 | (shifted & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def relation_order(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def evenly_spaced(items: list[tuple], limit: int) -> list[tuple]:
    if len(items) <= limit:
        return items
    return [items[(i * len(items)) // limit] for i in range(limit)]


def metric_summary(name: str, rows: list[dict[str, object]], wall: float, certificates: Counter[str] | None = None) -> dict[str, object]:
    hits = sum(row['hit'] for row in rows)
    ranks = [row['rank'] for row in rows if row['rank'] is not None]
    overlaps = [row['overlap'] for row in rows if row.get('overlap') is not None]
    return {
        'name': name,
        'queries': len(rows),
        'candidate_hits': {'numerator': hits, 'denominator': len(rows)},
        'candidate_recall': {'numerator': hits, 'denominator': len(rows)},
        'literal_or_escape': {'numerator': len(rows) - hits, 'denominator': len(rows)},
        'weighted_mean_rank': {'numerator': sum(ranks), 'denominator': len(ranks)},
        'maximum_rank': max(ranks, default=None),
        'candidate_overlap_with_native': {'numerator': sum(overlaps), 'denominator': len(overlaps)} if overlaps else None,
        'wall_seconds': wall,
        'wall_seconds_per_query': wall / max(1, len(rows)),
        'certificate_states': dict(sorted(certificates.items())) if certificates is not None else {'exact_exhaustive': len(rows)},
    }


def candidate_row(candidates: list[int], actual: int, native_candidates: list[int] | None = None) -> dict[str, object]:
    rank = candidates.index(actual) + 1 if actual in candidates else None
    row = {'hit': int(rank is not None), 'rank': rank}
    if native_candidates is not None:
        row['overlap'] = len(set(candidates).intersection(native_candidates))
    return row


def rgb_distance(a: int, b: int) -> int:
    ar, ag, ab = rgb.rgb_tuple(a)
    br, bg, bb = rgb.rgb_tuple(b)
    return (ar - br) ** 2 + (ag - bg) ** 2 + (ab - bb) ** 2


def evaluate_domain(metadata: dict[str, object], segments: list[tuple[str, list[int], list[int]]]) -> dict[str, object]:
    train_segments = []
    test_transitions: list[tuple[str, int, int, int, int]] = []
    for stream_id, addresses, native_values in segments:
        split = len(addresses) // 2
        train_segments.append((stream_id, addresses[:split], native_values[:split]))
        for position in range(split + 1, len(addresses)):
            test_transitions.append((stream_id, position, addresses[position - 1], addresses[position], native_values[position - 1], native_values[position]))
    train_addresses = sorted({address for _stream, addresses, _native in train_segments for address in addresses})
    train_counts = Counter(address for _stream, addresses, _native in train_segments for address in addresses)
    train_native_by_address = {}
    for _stream, addresses, native_values in train_segments:
        for address, native_value in zip(addresses, native_values):
            train_native_by_address.setdefault(address, native_value)
    sampled = evenly_spaced(test_transitions, QUERY_LIMIT)
    relation_counts: dict[int, Counter[int]] = defaultdict(Counter)
    for _stream, addresses, _native in train_segments:
        for previous, current in zip(addresses, addresses[1:]):
            relation_counts[previous][current] += 1
    global_candidates = relation_order(train_counts)
    rgb_index = certificate.build_rgb_index(train_addresses)
    rgb_rows = []
    relation_rows = []
    global_rows = []
    native_rows = []
    overlap_rows = []
    certificate_states: Counter[str] = Counter()
    certificate_operations = Counter()
    rgb_started = time.perf_counter()
    rgb_mismatches = 0
    for _stream, _position, previous_address, actual_address, _previous_native, _actual_native in sampled:
        rgb_candidates, cert = certificate.retrieve_with_certificate(rgb_index, previous_address)
        exhaustive_rgb = sorted(train_addresses, key=lambda value: (rgb_distance(previous_address, value), value))[:MAX_CANDIDATES]
        if rgb_candidates != exhaustive_rgb:
            rgb_mismatches += 1
        certificate_states[cert['state']] += 1
        certificate_operations['populated_bins_visited'] += cert['populated_bins_visited']
        certificate_operations['gathered_values_final'] += cert['gathered_values']
        certificate_operations['distance_evaluations'] += cert['distance_evaluations']
        rgb_rows.append(candidate_row(rgb_candidates, actual_address))
        relation_rows.append(candidate_row(relation_order(relation_counts.get(previous_address, Counter())), actual_address))
        global_rows.append(candidate_row(global_candidates, actual_address))
        if metadata['domain'] != 'image_rgb':
            native_candidates = sorted(train_addresses, key=lambda value: (abs(train_native_by_address[value] - _previous_native), train_native_by_address[value], value))[:MAX_CANDIDATES]
            native_rows.append(candidate_row(native_candidates, actual_address))
            overlap_rows.append({'hit': int(actual_address in rgb_candidates), 'rank': (rgb_candidates.index(actual_address) + 1 if actual_address in rgb_candidates else None), 'overlap': len(set(rgb_candidates).intersection(native_candidates))})
    rgb_wall = time.perf_counter() - rgb_started
    native_wall_start = time.perf_counter()
    if metadata['domain'] != 'image_rgb':
        # Recompute native candidates in a separate timed pass so metric costs
        # are not hidden inside the RGB certificate timing.
        native_rows = []
        for _stream, _position, previous_address, actual_address, previous_native, _actual_native in sampled:
            native_candidates = sorted(train_addresses, key=lambda value: (abs(train_native_by_address[value] - previous_native), train_native_by_address[value], value))[:MAX_CANDIDATES]
            native_rows.append(candidate_row(native_candidates, actual_address))
    native_wall = time.perf_counter() - native_wall_start
    relation_wall_start = time.perf_counter()
    relation_rows = [candidate_row(relation_order(relation_counts.get(item[2], Counter())), item[3]) for item in sampled]
    relation_wall = time.perf_counter() - relation_wall_start
    global_wall_start = time.perf_counter()
    global_rows = [candidate_row(global_candidates, item[3]) for item in sampled]
    global_wall = time.perf_counter() - global_wall_start
    rgb_summary = metric_summary('rgb_certificate', rgb_rows, rgb_wall, certificate_states)
    native_summary = metric_summary('native_exact_exhaustive', native_rows, native_wall) if native_rows else None
    relation_summary = metric_summary('relation_train_prefix', relation_rows, relation_wall)
    global_summary = metric_summary('global_frequency_train_prefix', global_rows, global_wall)
    if native_rows:
        rgb_summary['candidate_overlap_with_native'] = {'numerator': sum(row['overlap'] for row in overlap_rows), 'denominator': len(overlap_rows)}
    return {
        **metadata,
        'split': {'rule': 'each stream split at midpoint; transitions remain internal to test suffix', 'train_addresses': len(train_addresses), 'test_transitions_available': len(test_transitions), 'retrieval_queries_sampled': len(sampled)},
        'metrics': {'rgb_certificate': rgb_summary, 'native_domain': native_summary, 'relation_train_prefix': relation_summary, 'global_frequency_train_prefix': global_summary},
        'exact_operation_counts': {
            'rgb_certificate': dict(certificate_operations),
            'rgb_exhaustive_oracle_distance_evaluations': len(sampled) * len(train_addresses),
            'native_exhaustive_distance_evaluations': len(sampled) * len(train_addresses) if native_rows else 0,
            'relation_candidate_membership_checks': len(sampled) * MAX_CANDIDATES,
            'global_candidate_membership_checks': len(sampled) * MAX_CANDIDATES,
        },
        'certificate_validation': {'rgb_candidate_vs_exhaustive_mismatches': rgb_mismatches, 'all_rgb_candidates_match_exhaustive': rgb_mismatches == 0},
        'resource': {'peak_rss_kib_process': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss},
        'interpretation': {'rgb_semantic_claim': 'not made for non-image domains', 'native_metric': 'exact absolute integer-domain distance with deterministic value/address tie order' if native_rows else 'not applicable because image RGB is the native metric', 'relation_training_is_causal': True},
    }


def load_image(path: Path) -> tuple[dict[str, object], list[tuple[str, list[int], list[int]]]]:
    width, height, raw = rgb.load_sample(path, 256)
    addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    metadata = {'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping': 'packed RGB is native address and native metric', 'sample': {'width': width, 'height': height, 'pixel_sha256': hashlib.sha256(raw).hexdigest()}, 'replay_hash': hashlib.sha256(raw).hexdigest()}
    return metadata, [('raster', addresses, addresses)]


def load_audio(path: Path, max_frames: int) -> tuple[dict[str, object], list[tuple[str, list[int], list[int]]]]:
    with wave.open(str(path), 'rb') as wav:
        channels, sample_width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if sample_width != 2 or wav.getcomptype() != 'NONE':
            raise ValueError('expected uncompressed PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    samples = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    streams = []
    for channel in range(channels):
        native = samples[channel::channels]
        addresses = [audio_address(value) for value in native]
        if any(audio_sample(address) != value for address, value in zip(addresses, native)):
            raise AssertionError('audio mapping failed')
        streams.append((f'channel_{channel}', addresses, native))
    replay = hashlib.sha256(b''.join(address.to_bytes(3, 'big') for _id, addresses, _native in streams for address in addresses)).hexdigest()
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping': 'signed PCM16 to RGB(0, high_byte, low_byte)', 'source_metadata': {'channels': channels, 'sample_width_bytes': sample_width, 'sample_rate': rate, 'frames_available': frames, 'frames_used': used}, 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'replay_hash': replay, 'mapping_roundtrip': True}, streams


def load_puzzles(path: Path) -> tuple[dict[str, object], list[tuple[str, list[int], list[int]]]]:
    rows = []
    values = set()
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            native = [int(value) for value in ast.literal_eval(row['starting_values'])] + [int(value) for value in ast.literal_eval(row['targets'])]
            rows.append(native)
            values.update(native)
            values.add(int(row['value_limit']))
    codebook = {value: ordinal for ordinal, value in enumerate(sorted(values))}
    streams = [(f'row_{i}', [codebook[value] for value in native], native) for i, native in enumerate(rows)]
    roundtrip = all(codebook[value] == address for (_row, addresses, native), native_value in [] for value, address in []) if False else all(sorted(values)[address] == value for _row, addresses, native in streams for value, address in zip(native, addresses))
    replay = hashlib.sha256(b''.join(address.to_bytes(3, 'big') for _id, addresses, _native in streams for address in addresses)).hexdigest()
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping': 'sorted integer codebook ordinal as RGB address', 'rows': len(rows), 'unique_exact_values': len(values), 'codebook_size': len(codebook), 'replay_hash': replay, 'mapping_roundtrip': roundtrip, 'proximity_interpretation': 'ordinal RGB distance is not assumed semantic'}, streams


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = []
    for path in args.images:
        metadata, streams = load_image(path.resolve())
        domains.append(evaluate_domain(metadata, streams))
    metadata, streams = load_audio(args.audio.resolve(), args.max_audio_frames)
    domains.append(evaluate_domain(metadata, streams))
    metadata, streams = load_puzzles(args.puzzles.resolve())
    domains.append(evaluate_domain(metadata, streams))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'candidate_limit': MAX_CANDIDATES, 'query_limit_per_domain': QUERY_LIMIT, 'rgb_certificate': 'strict unvisited-bin lower bound with packed-value tie rule', 'native_certificate': 'exact exhaustive training-palette scan for sampled queries', 'causal_split': 'stream midpoint; no cross-stream transitions'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'all_rgb_certificate_oracles_pass': all(domain['certificate_validation']['all_rgb_candidates_match_exhaustive'] for domain in domains)}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass'] and result['all_rgb_certificate_oracles_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output':str(args.output),'all_checks_pass':result['all_checks_pass'],'domains':[{'domain':d['domain'],'queries':d['split']['retrieval_queries_sampled'],'rgb':d['metrics']['rgb_certificate'],'native':d['metrics']['native_domain']} for d in domains]},indent=2))
    if not result['all_checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
