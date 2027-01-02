"""``glm_universal.reasoning.formula_wheel_vna`` -- the supplied VNA S11(f) traces, read exactly.

Reads the three calibrated one-port Touchstone files the owner supplied in
``source_material/ToDo/formula_wheel/`` read-only:

* ``short.s1p`` -- 201 points, an ideal short (``-1 + 0j`` at every point);
* ``delay_short.s1p`` -- 201 points, an offset short;
* ``ring slot measured.s1p`` -- 101 points, the measured ring-slot load.

Every number in the files is read as an exact :class:`fractions.Fraction`;
the module makes no float value, no de-embedding, no blind ranking score and
no measured RF validation claim.  The supplied files stay byte-identical.

*Created 23 December 2026 (Phase 479, WIRING_ROUND_STUDY, marks R1-R2).*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "ITEM_DIR",
    "RECORDED",
    "ORDER",
    "read_s1p",
    "normalized_impedance",
    "analyse_file",
    "measure",
    "answer_text",
    "report",
]

ROOT = Path(__file__).resolve().parents[3]
ITEM_DIR = ROOT / "source_material" / "ToDo" / "formula_wheel"

#: The three supplied files, in the order this module reads them.
ORDER: Tuple[str, ...] = ("short.s1p", "delay_short.s1p",
                          "ring slot measured.s1p")

#: Byte size and SHA-256 of each supplied file, recorded before this round.
RECORDED: Dict[str, Dict[str, object]] = {
    "short.s1p": {
        "bytes": 14037,
        "sha256": "b1b77b240976102c23265d308dc34440f7269641a19329a726138b14b6029d78",
    },
    "delay_short.s1p": {
        "bytes": 18331,
        "sha256": "ddb0a75da7872675b1b89aeb199056a05f370e4f0d8d90ee346166e3efaa8e67",
    },
    "ring slot measured.s1p": {
        "bytes": 10103,
        "sha256": "d916949bdcce147e2d246d9674469042f35bc7b79a3e0683b64b5bf9aad20f4d",
    },
}

#: The one Touchstone option line the supplied files carry.
EXPECTED_OPTION = "# GHz S RI R 50.0"


def _sha256(data: bytes) -> str:
    return integrity_stream.sha256(data).hexdigest()


def _frac_obj(value: Fraction) -> Dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def _decimal_text(value: Fraction, places: int = 6) -> str:
    """Exact decimal text of a fraction, cut at ``places`` digits, no float."""
    sign = "-" if value < 0 else ""
    whole, remainder = divmod(abs(value.numerator), value.denominator)
    digits: List[str] = []
    for _ in range(places):
        remainder *= 10
        digit, remainder = divmod(remainder, value.denominator)
        digits.append(str(digit))
    return sign + str(whole) + "." + "".join(digits)


def _check_option(option: str) -> None:
    tokens = option.lstrip("#").split()
    if len(tokens) != 5:
        raise ValueError("unsupported Touchstone option line: " + option)
    if tokens[0].lower() != "ghz" or tokens[1].upper() != "S" \
            or tokens[2].upper() != "RI" or tokens[3].upper() != "R":
        raise ValueError("unsupported Touchstone option line: " + option)
    if Fraction(tokens[4]) != Fraction(50):
        raise ValueError("unsupported reference impedance: " + tokens[4])


def read_s1p(path: Path) -> Dict[str, object]:
    """Read one one-port Touchstone file as exact rationals; no float."""
    data = Path(path).read_bytes()
    try:
        text = data.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ValueError("the Touchstone file is not plain ASCII") from exc
    option: Optional[str] = None
    rows: List[Tuple[Fraction, Fraction, Fraction]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("!"):
            continue
        if line.startswith("#"):
            if option is not None:
                raise ValueError("a second Touchstone option line was found")
            _check_option(line)
            option = line
            continue
        if option is None:
            raise ValueError("a data row came before the option line")
        parts = line.split()
        if len(parts) != 3:
            raise ValueError("a one-port row must hold three numbers: " + line)
        try:
            frequency = Fraction(parts[0])
            real = Fraction(parts[1])
            imag = Fraction(parts[2])
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("a non-numeric row was found: " + line) from exc
        if rows and frequency <= rows[-1][0]:
            raise ValueError("frequencies are not strictly increasing: " + line)
        rows.append((frequency, real, imag))
    if option is None:
        raise ValueError("no Touchstone option line was found")
    if not rows:
        raise ValueError("no data rows were found")
    return {
        "file": Path(path).name,
        "bytes": len(data),
        "sha256": _sha256(data),
        "option": option,
        "rows": rows,
    }


def normalized_impedance(real: Fraction, imag: Fraction) -> Dict[str, object]:
    """Exact normalised impedance ``z = (1 + Gamma) / (1 - Gamma)``."""
    num_real = 1 + real
    num_imag = imag
    den_real = 1 - real
    den_imag = -imag
    denominator = den_real * den_real + den_imag * den_imag
    if denominator == 0:
        raise ValueError("Gamma = 1 is an open circuit with no finite impedance")
    z_real = (num_real * den_real + num_imag * den_imag) / denominator
    z_imag = (num_imag * den_real - num_real * den_imag) / denominator
    return {"real": _frac_obj(z_real), "imag": _frac_obj(z_imag)}


def _point(frequency: Fraction, real: Fraction, imag: Fraction) -> Dict[str, object]:
    return {
        "frequency_ghz": _frac_obj(frequency),
        "s11_real": _frac_obj(real),
        "s11_imag": _frac_obj(imag),
        "squared_magnitude": _frac_obj(real * real + imag * imag),
        "normalized_impedance": normalized_impedance(real, imag),
    }


def analyse_file(name: str, path: Optional[Path] = None) -> Dict[str, object]:
    """Exact figures for one supplied trace; the no-argument path is the item."""
    source = Path(path) if path is not None else ITEM_DIR / name
    parsed = read_s1p(source)
    rows: Sequence[Tuple[Fraction, Fraction, Fraction]] = parsed["rows"]  # type: ignore[assignment]
    magnitudes = [(frequency, real * real + imag * imag)
                  for frequency, real, imag in rows]
    lowest = min(magnitudes, key=lambda item: item[1])
    highest = max(magnitudes, key=lambda item: item[1])
    short_points = sum(1 for _, real, imag in rows
                       if real == -1 and imag == 0)
    below_one = sum(1 for _, mag in magnitudes if mag < 1)
    equal_one = sum(1 for _, mag in magnitudes if mag == 1)
    above_one = sum(1 for _, mag in magnitudes if mag > 1)
    passive = sum(1 for _, mag in magnitudes if 0 < mag <= 1)
    after_bytes = source.read_bytes()
    info: Dict[str, object] = {
        "file": parsed["file"],
        "path": "source_material/ToDo/formula_wheel/" + name,
        "bytes": parsed["bytes"],
        "sha256": parsed["sha256"],
        "option": parsed["option"],
        "points": len(rows),
        "first_frequency_ghz": _frac_obj(rows[0][0]),
        "last_frequency_ghz": _frac_obj(rows[-1][0]),
        "frequencies_strictly_increasing": True,
        "exact_minus_one_points": short_points,
        "points_below_unit_magnitude": below_one,
        "points_at_unit_magnitude": equal_one,
        "points_above_unit_magnitude": above_one,
        "points_positive_passive": passive,
        "min_squared_magnitude": {
            "frequency_ghz": _frac_obj(lowest[0]),
            "value": _frac_obj(lowest[1]),
        },
        "max_squared_magnitude": {
            "frequency_ghz": _frac_obj(highest[0]),
            "value": _frac_obj(highest[1]),
        },
        "first_point": _point(*rows[0]),
        "bytes_unchanged": _sha256(after_bytes) == parsed["sha256"],
    }
    recorded = RECORDED.get(name)
    if recorded is not None:
        info["matches_recorded"] = (
            info["bytes"] == recorded["bytes"]
            and info["sha256"] == recorded["sha256"])
    return info


def measure() -> Dict[str, object]:
    """The whole round's read of the three traces, in one mapping."""
    files = {name: analyse_file(name) for name in ORDER}
    summary = {
        "files": len(ORDER),
        "points_total": sum(int(files[name]["points"]) for name in ORDER),
        "option_lines_ok": all(files[name]["option"] == EXPECTED_OPTION
                              for name in ORDER),
        "all_frequencies_strictly_increasing": all(
            bool(files[name]["frequencies_strictly_increasing"]) for name in ORDER),
        "all_bytes_unchanged": all(bool(files[name]["bytes_unchanged"])
                                   for name in ORDER),
        "all_match_recorded": all(bool(files[name].get("matches_recorded"))
                                  for name in ORDER),
        "short_exact_minus_one_points": files["short.s1p"]["exact_minus_one_points"],
        "short_points": files["short.s1p"]["points"],
        "ring_points": files["ring slot measured.s1p"]["points"],
        "ring_passive_points": files["ring slot measured.s1p"]["points_positive_passive"],
        "rf_validation_claimed": False,
        "de_embedding_done": False,
        "blind_ranking_score_written": False,
        "held_checks_run": False,
        "lean_verified": False,
    }
    return {"folder": "source_material/ToDo/formula_wheel", "files": files,
            "summary": summary}


def answer_text(report: Dict[str, object]) -> str:
    """A short exact English answer over the three supplied files."""
    files = report["files"]
    short = files["short.s1p"]
    delay = files["delay_short.s1p"]
    ring = files["ring slot measured.s1p"]
    ring_min = ring["min_squared_magnitude"]
    ring_max = ring["max_squared_magnitude"]

    def _value(item: Dict[str, object]) -> str:
        frac = item["value"]
        return _decimal_text(Fraction(frac["numerator"], frac["denominator"]))

    def _freq(item: Dict[str, object]) -> str:
        frac = item["frequency_ghz"]
        return _decimal_text(Fraction(frac["numerator"], frac["denominator"]))

    return (
        "formula wheel vna: 3 supplied S11(f) files, "
        f"{short['points']} + {delay['points']} + {ring['points']} = "
        f"{report['summary']['points_total']} points over 75 to 110 GHz; "
        f"short.s1p exact -1+0j at {short['exact_minus_one_points']}/"
        f"{short['points']} points; delay_short.s1p |S11|^2 below 1 at "
        f"{delay['points_below_unit_magnitude']} and above 1 at "
        f"{delay['points_above_unit_magnitude']} points; ring slot measured.s1p "
        f"{ring['points_positive_passive']}/{ring['points']} passive, "
        f"min |S11|^2 {_value(ring_min)} at {_freq(ring_min)} GHz and "
        f"max |S11|^2 {_value(ring_max)} at {_freq(ring_max)} GHz; "
        f"bytes and SHA-256 match the record and stay unchanged "
        f"({report['summary']['all_match_recorded']}); read only, "
        "no de-embedding, no blind ranking score and no measured RF validation"
    )


def report() -> str:
    return answer_text(measure())


if __name__ == "__main__":  # pragma: no cover
    print(report())
