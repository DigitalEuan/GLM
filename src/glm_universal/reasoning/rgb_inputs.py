"""``glm_universal.reasoning.rgb_inputs`` -- the supplied RGB audio and puzzle inputs, read exactly.

Reads the two supplied inputs the owner named for ``rgb_study`` read-only:

* ``source_material/ToDo/rgb_study/kittenstrike1-quothello-therequot-158832.mp3``
  -- 43,467 bytes, parsed at MPEG-1 Layer III frame-header level only (52
  frames, 59,904 frame samples, 256 kbps, 44,100 Hz, joint stereo); no PCM
  decode is done and no ``.wav`` file is written;
* ``source_material/done/hiding_in_floats/elf/puzzles.csv`` -- 1,000 rows whose
  ``starting_values`` and ``targets`` lengths equal the 1,000 stored Step 41
  stream lengths in both views.

Supplied bytes are read, never edited; no supplied script is run or imported.
Exact integers only.

*Created 23 December 2026 (Phase 479, WIRING_ROUND_STUDY, marks R3-R5).*
"""

from __future__ import annotations

import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import io
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple

__all__ = [
    "AUDIO_PATH",
    "PUZZLES_PATH",
    "STEP41_PATH",
    "audio_report",
    "puzzle_report",
    "inputs_answer",
    "answer_text",
    "report",
]

ROOT = Path(__file__).resolve().parents[3]
AUDIO_PATH = (ROOT / "source_material" / "ToDo" / "rgb_study"
              / "kittenstrike1-quothello-therequot-158832.mp3")
PUZZLES_PATH = (ROOT / "source_material" / "done" / "hiding_in_floats"
                / "elf" / "puzzles.csv")
STEP41_PATH = (ROOT / "source_material" / "ToDo" / "rgb_study" / "working"
               / "phase5_step41_reversible_read_perspectives.json")

RECORDED_AUDIO = {
    "bytes": 43467,
    "sha256": "4fd527d163cbb492af6287bc6ee0eb54478dc40085460b68b91ad652b3305cf5",
}
RECORDED_PUZZLES = {
    "bytes": 416612,
    "sha256": "b0c70d849eca078a0e1cf9a4f7b47fd40b7435663f6f84de6725f84724500428",
}

PUZZLE_COLUMNS = ["id", "starting_values", "targets", "value_limit", "registers"]
STEPS41_VIEWS = ("ordinal_value_address", "row_local_gap_address")

#: MPEG-1 Layer III tables (kbps and Hz).  Only MPEG-1 Layer III is read.
_BITRATES = (0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256,
             320, 0)
_SAMPLE_RATES = (44100, 48000, 32000, 0)
_CHANNEL_MODES = {0: "stereo", 1: "joint stereo", 2: "dual channel",
                  3: "single channel"}


def _sha256(data: bytes) -> str:
    return integrity_stream.sha256(data).hexdigest()


def _frac_obj(value: Fraction) -> Dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def parse_mp3(data: bytes) -> Dict[str, object]:
    """Parse MPEG-1 Layer III frame headers exactly; never decodes audio."""
    if data[:3] == b"ID3":
        raise ValueError("an ID3v2 tag is not read by this header parser")
    position = 0
    lengths: List[int] = []
    bitrates: List[int] = []
    sample_rates: List[int] = []
    channels: List[int] = []
    modes: List[int] = []
    while position < len(data):
        if position + 4 > len(data):
            raise ValueError("a truncated frame header was found")
        header = int.from_bytes(data[position:position + 4], "big")
        if (header >> 21) & 0x7FF != 0x7FF:
            raise ValueError("a frame sync word was not found at byte "
                             + str(position))
        version = (header >> 19) & 3
        layer = (header >> 17) & 3
        if version != 3 or layer != 1:
            raise ValueError("only MPEG-1 Layer III frames are read")
        bitrate_index = (header >> 12) & 15
        rate_index = (header >> 10) & 3
        padding = (header >> 9) & 1
        mode = (header >> 6) & 3
        if bitrate_index in (0, 15) or rate_index == 3:
            raise ValueError("a free, bad or reserved frame header was found")
        bitrate = _BITRATES[bitrate_index] * 1000
        rate = _SAMPLE_RATES[rate_index]
        length = 144 * bitrate // rate + padding
        if position + length > len(data):
            raise ValueError("a truncated frame was found at byte "
                             + str(position))
        lengths.append(length)
        bitrates.append(bitrate)
        sample_rates.append(rate)
        modes.append(mode)
        channels.append(1 if mode == 3 else 2)
        position += length
    if not lengths:
        raise ValueError("no MPEG frames were found")
    if position != len(data):
        raise ValueError("frame lengths do not cover the file exactly")
    return {
        "frames": len(lengths),
        "frame_lengths": sorted(set(lengths)),
        "frame_bytes": sum(lengths),
        "skipped_bytes": 0,
        "bitrates_kbps": sorted({value // 1000 for value in bitrates}),
        "sample_rates_hz": sorted(set(sample_rates)),
        "channels": sorted(set(channels)),
        "channel_modes": sorted({_CHANNEL_MODES[mode] for mode in modes}),
        "samples_per_frame": 1152,
        "samples": len(lengths) * 1152,
        "has_id3v2": False,
        "has_xing": b"Xing" in data,
        "has_info": b"Info" in data,
        "lame_offset": data.find(b"LAME"),
    }


def audio_report(path: Optional[Path] = None) -> Dict[str, object]:
    """Read the supplied audio file and report its exact MPEG header figures."""
    source = Path(path) if path is not None else AUDIO_PATH
    before = source.read_bytes()
    parsed = parse_mp3(before)
    after = source.read_bytes()
    sample_rate = parsed["sample_rates_hz"][0]
    duration = Fraction(parsed["samples"], sample_rate)
    return {
        "file": source.name,
        "path": "source_material/ToDo/rgb_study/" + source.name
                if path is None else str(source),
        "bytes": len(before),
        "sha256": _sha256(before),
        "matches_recorded": (len(before) == RECORDED_AUDIO["bytes"]
                             and _sha256(before) == RECORDED_AUDIO["sha256"]),
        "bytes_unchanged": _sha256(after) == _sha256(before),
        "frames": parsed["frames"],
        "frame_lengths": parsed["frame_lengths"],
        "frame_bytes": parsed["frame_bytes"],
        "skipped_bytes": parsed["skipped_bytes"],
        "bitrates_kbps": parsed["bitrates_kbps"],
        "sample_rates_hz": parsed["sample_rates_hz"],
        "channels": parsed["channels"],
        "channel_modes": parsed["channel_modes"],
        "has_id3v2": parsed["has_id3v2"],
        "has_xing": parsed["has_xing"],
        "has_info": parsed["has_info"],
        "lame_offset": parsed["lame_offset"],
        "samples_per_frame": parsed["samples_per_frame"],
        "samples": parsed["samples"],
        "duration_seconds": _frac_obj(duration),
        "pcm_decoded": False,
        "wav_written": False,
    }


def parse_puzzles(text: str) -> List[Dict[str, object]]:
    """Parse the puzzle CSV rows; each row must hold two integer lists."""
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != PUZZLE_COLUMNS:
        raise ValueError("the puzzle CSV columns are not the declared five")
    rows: List[Dict[str, object]] = []
    for raw in reader:
        try:
            starting = json.loads(raw["starting_values"])
            targets = json.loads(raw["targets"])
        except (TypeError, ValueError) as exc:
            raise ValueError("a puzzle row does not hold JSON lists") from exc
        if not isinstance(starting, list) or not isinstance(targets, list):
            raise ValueError("a puzzle row's values are not lists")
        if not all(isinstance(value, int) and not isinstance(value, bool)
                   for value in starting + targets):
            raise ValueError("a puzzle row holds a non-integer value")
        rows.append({
            "id": raw["id"],
            "starting_tokens": len(starting),
            "target_tokens": len(targets),
            "tokens": len(starting) + len(targets),
        })
    if not rows:
        raise ValueError("no puzzle rows were found")
    return rows


def puzzle_report(path: Optional[Path] = None,
                  step41_path: Optional[Path] = None) -> Dict[str, object]:
    """Read the supplied puzzle CSV and compare its row lengths to Step 41."""
    source = Path(path) if path is not None else PUZZLES_PATH
    before = source.read_bytes()
    rows = parse_puzzles(before.decode("utf-8"))
    after = source.read_bytes()
    tokens = [int(row["tokens"]) for row in rows]
    stored_source = Path(step41_path) if step41_path is not None else STEP41_PATH
    stored = json.loads(stored_source.read_text(encoding="utf-8"))
    domain = next((item for item in stored.get("domains", [])
                   if item.get("domain") == "integer_puzzle_codebook"), None)
    if domain is None:
        raise ValueError("the stored Step 41 file has no puzzle domain")
    views: Dict[str, object] = {}
    for view in domain.get("views", []):
        name = str(view.get("name"))
        if name not in STEPS41_VIEWS:
            continue
        lengths = [int(stream["length"]) for stream in view.get("streams", [])]
        matched = sum(1 for left, right in zip(tokens, lengths)
                      if left == right)
        if len(lengths) != len(tokens):
            matched = min(matched, len(lengths))
            all_match = False
        else:
            all_match = matched == len(tokens)
        views[name] = {
            "streams": len(lengths),
            "matched_rows": matched,
            "tokens": sum(lengths),
            "all_rows_match": all_match,
        }
    return {
        "file": source.name,
        "path": "source_material/done/hiding_in_floats/elf/puzzles.csv"
                if path is None else str(source),
        "bytes": len(before),
        "sha256": _sha256(before),
        "matches_recorded": (len(before) == RECORDED_PUZZLES["bytes"]
                             and _sha256(before) == RECORDED_PUZZLES["sha256"]),
        "bytes_unchanged": _sha256(after) == _sha256(before),
        "columns": list(PUZZLE_COLUMNS),
        "rows": len(rows),
        "starting_tokens": sum(int(row["starting_tokens"]) for row in rows),
        "target_tokens": sum(int(row["target_tokens"]) for row in rows),
        "total_tokens": sum(tokens),
        "stored_step41": {
            "file": "working/phase5_step41_reversible_read_perspectives.json",
            "views": views,
            "all_rows_match": (len(views) == len(STEPS41_VIEWS)
                               and all(bool(item["all_rows_match"])
                                       for item in views.values())),
        },
        "supplied_scripts_run": False,
        "stored_measurements_retaken": False,
    }


def inputs_answer() -> Dict[str, object]:
    """Both supplied inputs, exact, for the ``rgb working`` inputs topic."""
    audio = audio_report()
    puzzle = puzzle_report()
    return {
        "audio": audio,
        "puzzle": puzzle,
        "supplied_bytes_unchanged": (bool(audio["bytes_unchanged"])
                                    and bool(puzzle["bytes_unchanged"])),
        "supplied_scripts_run": False,
        "pcm_decoded": False,
        "wav_written": False,
        "held_checks_run": False,
        "lean_verified": False,
    }


def answer_text(answer: Dict[str, object]) -> str:
    """A short exact English rendering of the inputs answer."""
    audio = answer["audio"]
    puzzle = answer["puzzle"]
    views = puzzle["stored_step41"]["views"]
    duration = audio["duration_seconds"]
    return (
        f"inputs: audio {audio['file']} {audio['bytes']} bytes, MPEG-1 Layer III "
        f"{audio['bitrates_kbps'][0]} kbps {audio['sample_rates_hz'][0]} Hz "
        f"{'/'.join(audio['channel_modes'])} {audio['frames']} frames, "
        f"{audio['samples']} frame samples, duration "
        f"{duration['numerator']}/{duration['denominator']} s, no PCM decode; "
        f"puzzle {puzzle['file']} {puzzle['rows']} rows, "
        f"{puzzle['starting_tokens']} starting + {puzzle['target_tokens']} "
        f"target = {puzzle['total_tokens']} tokens, Step 41 stored row lengths "
        f"agree {views.get('ordinal_value_address', {}).get('matched_rows')}/"
        f"{puzzle['rows']} ordinal_value_address and "
        f"{views.get('row_local_gap_address', {}).get('matched_rows')}/"
        f"{puzzle['rows']} row_local_gap_address; supplied bytes unchanged "
        f"{answer['supplied_bytes_unchanged']}"
    )


def report() -> str:
    return answer_text(inputs_answer())


if __name__ == "__main__":  # pragma: no cover
    print(report())
