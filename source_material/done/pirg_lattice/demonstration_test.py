"""Readable Phase 5 demonstrations for the Absolute Exactness Protocol.

Run from source_material/ToDo/hiding_in_floats:

    PYTHONPATH=. python -m pirg_lattice.demonstration_test
    PYTHONPATH=. python -m pirg_lattice.demonstration_test --replay \
        pirg_lattice/results/generated/phase5_demonstrations.json

The exact paths use Fraction and integer arithmetic.  Floats appear only in the
separate adversarial baseline printed for the two 2^-60 boundary cases.
"""
from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path

from .core.decide import decide
from .core.fibre import orbit, terminates
from .core.pirg_core import reconstruct_mod
from .expand.anchor import Anchor, congruent
from .experiment_runner import CASES, check_case, run_case

F = Fraction
DEFAULT_OUTPUT = Path("pirg_lattice/results/generated/phase5_demonstrations.json")


def fraction_text(x):
    return f"{x.numerator}/{x.denominator}"


def bracket_text(bracket):
    a, b, c, d = bracket
    right = "infinity" if d == 0 else f"{c}/{d}"
    return f"[{a}/{b}, {right}]"


def decide_case(case_id, x, boundary, cap, expected_label, float_baseline=False):
    label, bracket = decide(x, boundary, cap)
    truth = "cert_event" if x < boundary else "cert_not_event"
    item = {
        "id": case_id,
        "kind": "decision",
        "exact_input": {
            "x": fraction_text(x),
            "boundary": fraction_text(boundary),
            "cap": cap,
            "event": "x < boundary",
        },
        "result": label,
        "truth": truth,
        "evidence": bracket_text(bracket),
        "expected": expected_label,
    }
    if float_baseline:
        fx, fb = float(x), float(boundary)
        item["float_baseline"] = {
            "x_equals_boundary_after_float": fx == fb,
            "float_verdict": "event" if fx < fb else "not_event",
            "exact_values_differ": x != boundary,
        }
        assert fx == fb, f"adversarial baseline did not collapse for {case_id}"
        assert x != boundary, f"exact inputs unexpectedly equal for {case_id}"
    assert label == expected_label, (case_id, label, expected_label)
    if label.startswith("cert_"):
        assert label == truth, (case_id, label, truth)
    return item


def build_demonstrations():
    cases = []
    eps = F(1, 2**60)
    x = F(1, 3)
    cases.append(decide_case(
        "decision-near-boundary-above",
        x,
        x + eps,
        2**30,
        "cert_event",
        float_baseline=True,
    ))
    cases.append(decide_case(
        "decision-near-boundary-below",
        x,
        x - eps,
        2**30,
        "cert_not_event",
        float_baseline=True,
    ))
    cases.append(decide_case(
        "decision-coarse-cap-inconclusive",
        F(9, 20),
        F(2, 5),
        3,
        "inconclusive",
    ))

    for case_id, n, d, expected in [
        ("radix-terminating-1-over-8", 1, 8, True),
        ("radix-repeating-1-over-7", 1, 7, False),
    ]:
        residues, digits, mu, lam = orbit(n, d)
        result = terminates(n, d)
        assert result == expected
        cases.append({
            "id": case_id,
            "kind": "radix",
            "exact_input": {"numerator": n, "denominator": d, "base": 10},
            "result": result,
            "truth": expected,
            "evidence": {
                "residues": residues,
                "digits": digits,
                "mu": mu,
                "lambda": lam,
            },
        })

    for case_id, n, d in [
        ("reconstruction-positive-39-over-29", 39, 29),
        ("reconstruction-negative-39-over-29", -39, 29),
    ]:
        modulus, height_bound = 10009, 40
        residue = (n % modulus) * pow(d, -1, modulus) % modulus
        recovered = reconstruct_mod(residue, modulus, height_bound)
        expected = (n, d)
        assert recovered == expected, (case_id, recovered, expected)
        cases.append({
            "id": case_id,
            "kind": "reconstruction",
            "exact_input": {
                "source_ratio": fraction_text(F(n, d)),
                "modulus": modulus,
                "height_bound": height_bound,
                "residue": residue,
            },
            "result": fraction_text(F(*recovered)),
            "truth": fraction_text(F(n, d)),
            "evidence": "recovered ratio re-embeds to the supplied residue",
        })

    defined = Anchor(F(1, 5), 3)
    defined.lift()
    assert defined.hats == [2, 2]
    assert all(congruent(defined.x, h, m) for m, h in zip(defined.levels, defined.hats))
    cases.append({
        "id": "anchor-defined-1-over-5-mod-3",
        "kind": "anchor",
        "exact_input": {"x": "1/5", "initial_modulus": 3},
        "result": {"levels": defined.levels, "residues": defined.hats},
        "truth": "defined at every tested level",
        "evidence": "all residue audits pass",
    })

    split = Anchor(F(1, 3), 3)
    split.lift()
    assert split.hats == [None, None]
    cases.append({
        "id": "anchor-undefined-split-prime-1-over-3-mod-3",
        "kind": "anchor",
        "exact_input": {"x": "1/3", "initial_modulus": 3},
        "result": {"levels": split.levels, "residues": split.hats},
        "truth": "undefined because denominator is not invertible",
        "evidence": "None is returned honestly at both levels",
    })

    for case_name in CASES:
        data = run_case(case_name)
        ok, message = check_case(data)
        assert ok, message
        cases.append({
            "id": f"e5b-{case_name}",
            "kind": "exact-cost",
            "exact_input": {"model": data["model"], "x0": data["x0"], "c": data["c"]},
            "result": {
                "rows": len(data["rows"]),
                "first_row": data["rows"][0],
                "last_row": data["rows"][-1],
            },
            "truth": "replay cap-step law passes",
            "evidence": data["measurements"],
        })

    labels = {item["result"] for item in cases if item["kind"] == "decision"}
    assert {"cert_event", "cert_not_event", "inconclusive"} <= labels
    assert any(item["kind"] == "anchor" and None in item["result"]["residues"] for item in cases)
    return {
        "schema_version": 1,
        "experiment": "Phase5-demonstrations",
        "arithmetic": "exact paths use fractions.Fraction and integers",
        "float_scope": "float is used only for the explicitly labelled adversarial baseline",
        "case_count": len(cases),
        "cases": cases,
    }


def print_case(item):
    result = item["result"]
    if isinstance(result, dict):
        result = json.dumps(result, separators=(",", ":"))
    exact_input = json.dumps(item["exact_input"], separators=(",", ":"), sort_keys=True)
    print(f"PASS {item['id']}: input={exact_input}; result={result}; truth={item['truth']}; evidence={item['evidence']}")
    if "float_baseline" in item:
        print(f"  FLOAT BASELINE: {item['float_baseline']}")


def main():
    parser = ArgumentParser(description="Run readable exactness demonstrations")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    if args.replay:
        data = json.loads(args.replay.read_text())
        assert data["experiment"] == "Phase5-demonstrations"
        assert data["case_count"] == len(data["cases"])
        print(f"REPLAY PASS {args.replay}: {data['case_count']} demonstration cases")
        for item in data["cases"]:
            print_case(item)
        return 0
    data = build_demonstrations()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(f"GENERATED {args.output}: {data['case_count']} demonstration cases")
    for item in data["cases"]:
        print_case(item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
