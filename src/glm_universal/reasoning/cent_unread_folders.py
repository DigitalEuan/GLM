"""``glm_universal.reasoning.cent_unread_folders`` -- the three unread folders
of the supplied ``cent_compiler_v12`` item, read exactly.

*Created 20 December 2026* (Phase 417, `CENT_UNREAD_FOLDERS_STUDY.md`).

The D23 register in `CENT_WHEELS_STUDY.md` left three folders of the supplied
item unread: ``patches/``, ``review/`` and ``tools/``.  This module reads them
without importing supplied code and without changing a supplied byte:

* ``patches/`` -- three ``git diff`` files and their README; the audit counts
  the diff sections, checks that ``d8`` and ``d9`` are subsets of ``d10``,
  confirms the seven files ``d10`` adds are present, and runs a reverse dry-run
  of ``d10`` against a scratch copy (the four absent ``.DS_Store`` mode-only
  sections are dropped and named).
* ``review/refuter_demo.py --json`` -- the compiler's own Tier-D refutation
  ledger: 13 instances, 8 generated negatives, 10 derived obligations and one
  retired lead.
* ``tools/export_capabilities.py`` -- the compiler's capability registry:
  29 atomic and 12 composite primitives, 41 contracts, all marked
  ``implemented_tested``.

The reconciliation is the new fact: the registry gives ``scale`` a contract
and status ``implemented_tested``, while the compiler's own ``cent transfer
scale`` lookup refuses it as an unknown operation contract (the transfer
lookup knows 10 names).  ``sqrt`` and ``div`` are in both and pass transfer
validation 3 of 3.  The registry is a declaration of primitive support; it is
not a promise that every named primitive has a transfer adapter.

Every value on the report is an integer, a boolean, a string or ``None``; no
float is built on the path (D7).
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import cent_bridge
from .cent_certificate_gaps import item_snapshot as _shared_snapshot

__all__ = [
    "STUDY", "TARGET_FOLDERS", "PATCH_NAMES", "NEW_FILES", "TRANSFER_PROBES",
    "UnreadFolderRefusal", "item_snapshot", "report", "marks", "marks_report",
    "summary_lines", "topic_text",
]

STUDY = "CENT_UNREAD_FOLDERS_STUDY"
TARGET_FOLDERS = ("patches", "review", "tools")
PATCH_NAMES = ("d8_origination.patch", "d9_origination.patch", "d10_unblock.patch")
PATCH_PREFIX = "source_material/cent_compiler_v12/"
NEW_FILES = (
    "cent_compiler/origination.py",
    "cent_compiler/origination_scale.py",
    "examples/origination/README.md",
    "examples/origination/ledger.json",
    "examples/origination/ledger_scale.json",
    "tests/test_origination.py",
    "wheels/W42.json",
)
TRANSFER_PROBES = ("scale", "sqrt", "div")
RETIRED_LEAD = "nematic-q-tensor-bounding-box"
OBLIGATION_KINDS = {
    "observable-separation": 8,
    "bounded-state": 1,
    "mean-reconstruction": 1,
}


class UnreadFolderRefusal(Exception):
    """The audit could not read a supplied folder or its output, and says why."""


def item_snapshot() -> Dict[str, object]:
    """The shared non-cache digest of the supplied item."""
    try:
        return _shared_snapshot()
    except Exception as exc:  # the shared helper raises its own refusal type
        raise UnreadFolderRefusal(str(exc)) from exc


def _relative_path(path: str) -> str:
    return path[len(PATCH_PREFIX):] if path.startswith(PATCH_PREFIX) else path


def _patch_stats(path: Path) -> Dict[str, object]:
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^diff --git ", text)[1:]
    changed: List[str] = []
    mode_only: List[str] = []
    new_files: List[str] = []
    hunks = 0
    adds = 0
    dels = 0
    for section in sections:
        lines = section.splitlines()
        if not lines:
            continue
        match = re.match(r"a/(\S+) b/(\S+)", lines[0])
        if not match:
            continue
        target = _relative_path(match.group(2))
        body = lines[1:]
        hunk_count = sum(1 for line in body if line.startswith("@@"))
        if "new file mode" in "\n".join(body[:3]):
            new_files.append(target)
        if hunk_count:
            changed.append(target)
            hunks += hunk_count
            adds += sum(1 for line in body
                        if line.startswith("+") and not line.startswith("+++"))
            dels += sum(1 for line in body
                        if line.startswith("-") and not line.startswith("---"))
        else:
            mode_only.append(target)
    return {
        "file": path.name,
        "bytes": len(text.encode("utf-8")),
        "sections": len(sections),
        "changed": len(changed),
        "mode_only": len(mode_only),
        "hunks": hunks,
        "adds": adds,
        "dels": dels,
        "new_files": sorted(new_files),
        "changed_paths": sorted(changed),
        "mode_only_paths": sorted(mode_only),
    }


def _reverse_patch_check(folder: Path, patch_text: str) -> Dict[str, object]:
    """Reverse dry-run d10 on a scratch copy; never touches the supplied tree."""
    parts = re.split(r"(?m)^(?=diff --git )", patch_text)
    kept: List[str] = []
    dropped: List[str] = []
    for part in parts:
        if not part:
            continue
        head = part.splitlines()[0]
        if re.search(r"\.DS_Store\s*$", head):
            match = re.search(r"b/(\S+)", head)
            dropped.append(_relative_path(match.group(1)) if match else head)
        else:
            kept.append(part)
    rewritten = "".join(kept).replace(
        "a/" + PATCH_PREFIX, "a/").replace("b/" + PATCH_PREFIX, "b/")
    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp).joinpath("cent_compiler_v12")
        shutil.copytree(
            folder, target,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        try:
            completed = subprocess.run(
                ["patch", "--dry-run", "-R", "-p1", "--batch", "--forward",
                 "--no-backup-if-mismatch"],
                cwd=str(target),
                input=rewritten,
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise UnreadFolderRefusal(
                f"the reverse dry-run of d10 could not be run: {exc}") from exc
    combined = (completed.stdout or "") + "\n" + (completed.stderr or "")
    checked = sum(1 for line in combined.splitlines()
                  if line.startswith("checking file ")
                  or line.startswith("patching file "))
    failed = sum(1 for line in combined.splitlines()
                 if "FAILED" in line or "Hunk #" in line and "failed" in line.lower())
    return {
        "exit": completed.returncode,
        "checked_files": checked,
        "failed_hunks": failed,
        "dropped_ds_store_sections": len(dropped),
        "dropped": sorted(dropped),
        "clean": completed.returncode == 0 and failed == 0 and checked == 339,
    }


def _patch_view(folder: Path) -> Dict[str, object]:
    patches_dir = folder.joinpath("patches")
    readme = patches_dir.joinpath("README.md")
    if not readme.is_file():
        raise UnreadFolderRefusal(
            f"the supplied patches README is not in this checkout: {readme}")
    stats: Dict[str, Dict[str, object]] = {}
    for name in PATCH_NAMES:
        path = patches_dir.joinpath(name)
        if not path.is_file():
            raise UnreadFolderRefusal(
                f"the supplied patch is not in this checkout: {path}")
        stats[name] = _patch_stats(path)
    d8 = stats["d8_origination.patch"]
    d9 = stats["d9_origination.patch"]
    d10 = stats["d10_unblock.patch"]
    d10_changed = set(d10["changed_paths"])
    d10_new = set(d10["new_files"])
    present = sorted(name for name in d10["new_files"]
                     if folder.joinpath(name).is_file())
    missing = sorted(name for name in d10["new_files"]
                     if not folder.joinpath(name).is_file())
    reverse = _reverse_patch_check(
        folder, patches_dir.joinpath("d10_unblock.patch").read_text(encoding="utf-8"))
    subset_d8 = set(d8["changed_paths"]) <= d10_changed
    subset_d9 = set(d9["changed_paths"]) <= d10_changed
    subset_new_d8 = set(d8["new_files"]) <= d10_new
    subset_new_d9 = set(d9["new_files"]) <= d10_new
    return {
        "folder": "patches",
        "files": len(PATCH_NAMES) + 1,
        "readme_bytes": len(readme.read_text(encoding="utf-8").encode("utf-8")),
        "stats": stats,
        "d10_sections": d10["sections"],
        "d10_mode_only": d10["mode_only"],
        "d10_changed": d10["changed"],
        "d10_hunks": d10["hunks"],
        "d10_new_files": d10["new_files"],
        "new_files_present": present,
        "new_files_missing": missing,
        "d8_subset": bool(subset_d8 and subset_new_d8),
        "d9_subset": bool(subset_d9 and subset_new_d9),
        "d8_new_subset": subset_new_d8,
        "d9_new_subset": subset_new_d9,
        "d10_is_superset": bool(subset_d8 and subset_d9
                               and subset_new_d8 and subset_new_d9),
        "d10_readme_claim": "314 of 343 entries are mode-only and d10 is applied",
        "reverse_dry_run": reverse,
    }


def _refutation_view(ledger: Mapping[str, Any]) -> Dict[str, object]:
    summary = dict(ledger.get("summary") or {})
    instances = list(ledger.get("instances") or [])
    negatives = list(ledger.get("negatives") or [])
    obligations = list(ledger.get("obligations") or [])
    retired = list(ledger.get("retired_leads") or [])
    rows: List[Dict[str, object]] = []
    for negative in negatives:
        witness = negative.get("witness") or {}
        rows.append({
            "id": negative.get("id"),
            "schema": negative.get("schema"),
            "probe": witness.get("probe"),
            "left": witness.get("left"),
            "right": witness.get("right"),
            "left_value": witness.get("left_value"),
            "right_value": witness.get("right_value"),
            "retire_lead": negative.get("retire_lead") or "",
            "different": witness.get("left_value") != witness.get("right_value"),
        })
    obligation_rows = [{
        "id": item.get("id"),
        "kind": item.get("kind"),
        "schema": item.get("schema"),
        "authored": bool(item.get("authored")),
        "derived_from": item.get("derived_from"),
    } for item in obligations]
    kind_counts = {kind: 0 for kind in OBLIGATION_KINDS}
    for row in obligation_rows:
        kind = str(row["kind"])
        kind_counts[kind] = int(kind_counts.get(kind, 0)) + 1
    retired_ids = sorted(str(item.get("lead_id")) for item in retired)
    checks = {
        "schema": ledger.get("schema") == "cent-tier-d-ledger/1",
        "generator": ledger.get("generator") == "tier-d-witness-search",
        "ok": ledger.get("ok") is True,
        "summary_counts": (
            summary.get("instances") == 13
            and summary.get("generated_negatives") == 8
            and summary.get("hand_declared_negatives") == 6
            and summary.get("exceeds_hand_declared") is True
            and summary.get("derived_obligations") == 10
            and summary.get("authored_obligations") == 0
            and summary.get("retired_leads") == 1
        ),
        "lengths": (
            len(instances) == 13 and len(negatives) == 8
            and len(obligations) == 10 and len(retired) == 1
        ),
        "witnesses": bool(rows) and all(
            row["schema"] == "cent-tier-d-witness/1" and row["different"]
            for row in rows),
        "obligations": (
            all(row["schema"] == "cent-tier-d-obligation/1"
                and row["authored"] is False and bool(row["derived_from"])
                for row in obligation_rows)
            and kind_counts == OBLIGATION_KINDS),
        "retired_lead": retired_ids == [RETIRED_LEAD],
    }
    return {
        "folder": "review",
        "schema": ledger.get("schema"),
        "generator": ledger.get("generator"),
        "ok": ledger.get("ok"),
        "summary": summary,
        "instances": instances,
        "negatives": negatives,
        "obligations": obligations,
        "retired_leads": retired,
        "negative_rows": rows,
        "obligation_rows": obligation_rows,
        "kind_counts": kind_counts,
        "retired_ids": retired_ids,
        "checks": checks,
        "all_checks": all(checks.values()),
    }


def _probe(operation: str, mechanism: Optional[str] = None) -> Dict[str, object]:
    try:
        payload = cent_bridge.transfer_validate(
            operation, target="glm-reference", mechanism=mechanism)
    except cent_bridge.CentUnavailable as exc:
        raise UnreadFolderRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        message = str(exc)
        if "failed with exit" in message and ": " in message:
            message = message.split(": ", 1)[1]
        return {
            "operation": operation,
            "requested_mechanism": mechanism,
            "status": "refused",
            "ok": False,
            "mechanism": None,
            "vectors": 0,
            "passed": 0,
            "reason": message,
        }
    artifact = payload.get("artifact") or {}
    metrics = payload.get("metrics") or {}
    return {
        "operation": operation,
        "requested_mechanism": mechanism,
        "status": "pass" if payload.get("ok") else "fail",
        "ok": bool(payload.get("ok")),
        "mechanism": artifact.get("mechanism"),
        "vectors": int(metrics.get("vectors") or 0),
        "passed": int(metrics.get("passed") or 0),
        "reason": "",
    }


def _capability_view(caps: Mapping[str, Any], folder: Path) -> Dict[str, object]:
    atomic = [str(name) for name in (caps.get("atomic") or [])]
    composite = [str(name) for name in (caps.get("composite") or [])]
    all_names = sorted(atomic + composite)
    contracts = dict(caps.get("contracts") or {})
    tiers = {str(key): [str(name) for name in value]
             for key, value in (caps.get("tiers") or {}).items()}
    tiers = {key: tiers[key] for key in sorted(tiers)}
    tier_counts = {key: len(value) for key, value in tiers.items()}
    by_status = {str(key): [str(name) for name in value]
                 for key, value in (caps.get("by_status") or {}).items()}
    by_status = {key: by_status[key] for key in sorted(by_status)}
    status_counts = {key: len(value) for key, value in by_status.items()}
    contract_status = {name: str((contracts.get(name) or {}).get("status") or "")
                       for name in all_names}
    status_set = sorted(set(contract_status.values()))
    checks = {
        "schema": caps.get("schema") == "cent-capabilities/1",
        "counts": (
            caps.get("atomic_count") == 29
            and caps.get("composite_count") == 12
            and len(atomic) == 29 and len(composite) == 12),
        "contracts": len(contracts) == 41 and set(all_names) == set(contracts),
        "statuses": (
            status_set == ["implemented_tested"]
            and status_counts.get("implemented_tested") == 41),
        "tiers": tier_counts == {
            "classical": 13, "conservative": 8, "continuum": 5,
            "stochastic_topological": 3},
        "named": all(name in contracts for name in ("scale", "sqrt", "div")),
    }
    return {
        "folder": "tools",
        "schema": caps.get("schema"),
        "atomic_count": caps.get("atomic_count"),
        "composite_count": caps.get("composite_count"),
        "atomic": atomic,
        "composite": composite,
        "contracts": contracts,
        "contract_status": contract_status,
        "tiers": tiers,
        "tier_counts": tier_counts,
        "by_status": by_status,
        "status_counts": status_counts,
        "checks": checks,
        "all_checks": all(checks.values()),
    }


def _reconciliation(capabilities: Mapping[str, object]) -> Dict[str, object]:
    contracts = capabilities.get("contracts") or {}
    registry_names = sorted(contracts)
    scale = _probe("scale")
    sqrt_probe = _probe("sqrt")
    div_probe = _probe("div", "log-domain-arithmetic")
    reason = str(scale.get("reason") or "")
    known: List[str] = []
    if "known:" in reason:
        known = sorted(part.strip().strip('"') for part in
                       reason.split("known:", 1)[1].split(",")
                       if part.strip().strip('"'))
    registry_not_in_transfer = sorted(
        name for name in registry_names if name not in known)
    transfer_not_in_registry = sorted(
        name for name in known if name not in registry_names)
    scale_contract = contracts.get("scale") or {}
    checks = {
        "lookup_size": len(known) == 10,
        "scale_refused": (
            scale.get("status") == "refused"
            and "unknown operation contract" in reason),
        "scale_in_registry": (
            "scale" in contracts
            and scale_contract.get("status") == "implemented_tested"
            and "scale" in registry_not_in_transfer),
        "sqrt_pass": (
            "sqrt" in contracts and "sqrt" in known
            and sqrt_probe.get("ok") is True
            and sqrt_probe.get("passed") == 3
            and sqrt_probe.get("vectors") == 3
            and sqrt_probe.get("mechanism") == "log-domain-sqrt"),
        "div_pass": (
            "div" in contracts and "div" in known
            and div_probe.get("ok") is True
            and div_probe.get("passed") == 3
            and div_probe.get("vectors") == 3
            and div_probe.get("mechanism") == "log-domain-arithmetic"),
    }
    return {
        "known_transfer_operations": known,
        "known_transfer_count": len(known),
        "registry_count": len(registry_names),
        "registry_not_in_transfer": registry_not_in_transfer,
        "transfer_not_in_registry": transfer_not_in_registry,
        "scale_contract_status": scale_contract.get("status"),
        "scale_mismatch": bool(checks["scale_refused"] and checks["scale_in_registry"]),
        "probes": {"scale": scale, "sqrt": sqrt_probe, "div": div_probe},
        "checks": checks,
        "all_checks": all(checks.values()),
    }


@lru_cache(maxsize=1)
def _build() -> Dict[str, object]:
    if not cent_bridge.available():
        raise UnreadFolderRefusal(
            f"the cent compiler is not in this checkout: {cent_bridge.cent_directory()}")
    folder = cent_bridge.cent_directory()
    before = item_snapshot()
    try:
        patch_view = _patch_view(folder)
        ledger = cent_bridge.refutation_ledger()
        capabilities = cent_bridge.capability_registry()
    except cent_bridge.CentUnavailable as exc:
        raise UnreadFolderRefusal(str(exc)) from exc
    except cent_bridge.CentError as exc:
        raise UnreadFolderRefusal(str(exc)) from exc
    refutation_view = _refutation_view(ledger)
    capability_view = _capability_view(capabilities, folder)
    reconciliation = _reconciliation(capability_view)
    after = item_snapshot()
    base: Dict[str, object] = {
        "study": STUDY,
        "folders": list(TARGET_FOLDERS),
        "folder_counts": {"patches": patch_view["files"], "review": 1, "tools": 1},
        "item": {"files": before["files"], "bytes": before["bytes"],
                 "sha256": before["sha256"]},
        "supplied_unchanged": before == after,
        "patches": patch_view,
        "refutations": refutation_view,
        "capabilities": capability_view,
        "reconciliation": reconciliation,
    }
    return base


def _marks_from(data: Mapping[str, object]) -> List[Tuple[str, str, bool]]:
    patches = data["patches"]
    refutations = data["refutations"]
    capabilities = data["capabilities"]
    reconciliation = data["reconciliation"]
    reverse = patches["reverse_dry_run"]
    p1 = (
        patches["d10_sections"] == 343
        and patches["d10_mode_only"] == 314
        and patches["d10_changed"] == 29
        and patches["d10_hunks"] == 73
        and len(patches["d10_new_files"]) == 7
        and patches["d10_new_files"] == sorted(NEW_FILES)
        and patches["new_files_missing"] == []
        and patches["d10_is_superset"] is True
        and reverse["clean"] is True
        and reverse["exit"] == 0
        and reverse["checked_files"] == 339
        and reverse["failed_hunks"] == 0
        and reverse["dropped_ds_store_sections"] == 4
    )
    r1 = bool(refutations["all_checks"])
    c1 = bool(capabilities["all_checks"])
    c2 = bool(reconciliation["all_checks"])
    return [
        ("P1", "d10 has 343 sections (314 mode-only, 29 changed, 73 hunks, 7 "
                "new files); d8/d9 are subsets; 7 new files exist; reverse "
                "dry-run checks 339 files cleanly", bool(p1)),
        ("R1", "refutation ledger: 13 instances, 8 generated negatives, 10 "
                "derived obligations, 0 authored, 1 retired lead; witnesses "
                "and obligations check", r1),
        ("C1", "capability registry: 29 atomic + 12 composite, 41 contracts, "
                "all implemented_tested, tiers 13/8/5/3", c1),
        ("C2", "registry/lookup reconciliation: scale refused as an unknown "
                "operation contract though implemented_tested; sqrt and div "
                "pass 3/3", c2),
    ]


def _report_from_id() -> Dict[str, object]:
    data = _build()
    got = _marks_from(data)
    out = dict(data)
    out["marks"] = {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }
    out["marks_detail"] = [
        {"mark": name, "statement": statement, "held": ok}
        for name, statement, ok in got
    ]
    return out


def marks() -> List[Tuple[str, str, bool]]:
    """The four module marks P1, R1, C1 and C2, before the figures."""
    return _marks_from(_build())


def marks_report() -> Dict[str, object]:
    got = marks()
    return {
        "marks": len(got),
        "met": [name for name, _, ok in got if ok],
        "missed": [name for name, _, ok in got if not ok],
    }


def report() -> Dict[str, object]:
    """The whole exact read-only report, JSON-serialisable and cached."""
    return _report_from_id()


def topic_text(topic: str) -> str:
    """One plain-English topic answer: patches, capabilities or refutations."""
    r = report()
    if topic == "patches":
        p = r["patches"]
        rev = p["reverse_dry_run"]
        return (
            f"{p['files']} files in patches/ ({p['d10_sections']} sections in "
            f"d10: {p['d10_mode_only']} mode-only, {p['d10_changed']} changed, "
            f"{p['d10_hunks']} hunks, {len(p['d10_new_files'])} new files); "
            f"d8 and d9 are subsets of d10: {p['d10_is_superset']}; all 7 new "
            f"files are present: {p['new_files_missing'] == []}; reverse "
            f"dry-run of d10 checks {rev['checked_files']} files, exit "
            f"{rev['exit']}, {rev['failed_hunks']} failed hunks (dropped "
            f"{rev['dropped_ds_store_sections']} absent .DS_Store sections); "
            f"d10 is applied and d8/d9 are superseded")
    if topic == "capabilities":
        c = r["capabilities"]
        rec = r["reconciliation"]
        return (
            f"{c['atomic_count']} atomic and {c['composite_count']} composite "
            f"primitives, {len(c['contracts'])} contracts, all "
            f"implemented_tested; tiers "
            + ", ".join(f"{k} {v}" for k, v in c["tier_counts"].items())
            + "; atomic: " + ", ".join(c["atomic"])
            + "; composite: " + ", ".join(c["composite"])
            + f"; reconciliation: transfer lookup knows {rec['known_transfer_count']} "
            f"names; scale is implemented_tested in the registry but refused as "
            f"an unknown operation contract; sqrt and div are in both and pass "
            f"3/3 fixed vectors")
    if topic == "refutations":
        f = r["refutations"]
        s = f["summary"]
        pairs = "; ".join(
            f"{row['probe']}: {row['left_value']} vs {row['right_value']}"
            for row in f["negative_rows"])
        return (
            f"{s['instances']} instances, {s['generated_negatives']} generated "
            f"negatives (hand-declared {s['hand_declared_negatives']}, exceeds "
            f"{s['exceeds_hand_declared']}), {s['derived_obligations']} derived "
            f"obligations (8 observable-separation, 1 bounded-state, 1 "
            f"mean-reconstruction), {s['authored_obligations']} authored, "
            f"{s['retired_leads']} retired lead {RETIRED_LEAD}; witnesses: "
            f"{pairs}")
    raise UnreadFolderRefusal(
        f"unknown topic {topic!r}; use patches, capabilities or refutations")


def summary_lines() -> Tuple[str, ...]:
    """Short plain lines for the CLI and study."""
    r = report()
    item = r["item"]
    return (
        "patches: " + topic_text("patches"),
        "refutations: " + topic_text("refutations"),
        "capabilities: " + topic_text("capabilities"),
        f"supplied item unchanged: {r['supplied_unchanged']} "
        f"({item['files']} non-cache files, {item['bytes']} bytes, "
        f"sha256 {str(item['sha256'])[:12]}...)",
    )
