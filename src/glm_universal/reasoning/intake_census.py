"""``glm_universal.reasoning.intake_census`` -- what the intake holds, and what
it says the machine can do.

The owner asked the question every reading of ``source_material/INTAKE.yaml``
should answer and none did: *of the material supplied, how much is recorded as
something the GLM can do, and how much is only a passing test?*  A record's
``kind`` and ``offers`` describe the item.  A ``test_results`` entry says a
script ran.  Neither says what the machine would gain, and a round that records
ten passing tests can therefore look like progress while the machine gains
nothing at all.

This module counts the population and the gap in it, from the ledger alone:

* **the population** -- every record, its stage, and the status of its parts;
* **the evidence of use** -- how many records carry a study, a measurement, an
  acceptance decision and a   ``glm_use`` (the command that reached the item
  through the GLM and what it showed);
* **the triage gap** -- the open records that carry no ``glm_gain``: nothing in
  them says what the item would give the machine, where it would be reached or
  what would show it;
* **the never-run backlog** -- the open records that no ``glm_use`` has ever
  been recorded for, so nothing says the machine was ever run on them.  The
  count is pinned in :data:`glm_universal.constants.INTAKE_NEVER_RUN`, and
  ``tests/test_intake_census.py`` fails when it grows or when it falls without
  the pin being lowered: a clear comes with the edit that records it.

It reads the ledger and the triage gate; it runs nothing and takes no
measurement of an item.  A record's own numbers are the ones it stores.

*Created 10 December 2026 (the intake-triage round: the owner's reading that
items were being taken in without their contents being used, and that
`item:model_sketch/reachability_boundary.py` brought the machine no
capability; the study is ``studies/INTAKE_TRIAGE_STUDY.md``).*

*Last altered 13 December 2026 (Phase 249: the never-run backlog counted and
pinned -- the open records no `glm_use` reaches, so a task taken for the list
and not for the machine is named by a count a test holds).*
"""
from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional

from ..constants import INTAKE_NEVER_RUN
from ..intake import gates as ig
from ..intake import ledger as il

__all__ = ["intake_census"]


def _count(records: List[Mapping[str, Any]], field: str) -> int:
    return sum(1 for rec in records if rec.get(field))


def intake_census(layout: Optional[il.Layout] = None
                  ) -> Dict[str, Any]:
    """The intake's population, and how much of it records a capability.

    Returns ``{records, stages, open, with_studies, with_measured,
    with_acceptance, with_glm_use, with_gain, parts, no_gain, holds,
    by_disposition, no_disposition, disposition_holds}``.
    ``no_gain`` names the open records whose triage says nothing about what
    the item would give the GLM, and ``holds`` is true when there are none.
    ``never_run`` names the open records with no ``glm_use``, and
    ``never_run_holds`` is true when the count equals the pinned figure.
    ``by_disposition`` counts the decisions the open records carry -- helps,
    covered, declined or elsewhere -- and ``no_disposition`` names those still
    without one (the owner's instruction of 10 December 2026: an item is read
    to a decision, not only looked at).
    """
    lay = layout or il.Layout.default()
    data = il.load(lay)
    records = [rec for rec in (data.get("items") or []) if isinstance(rec, Mapping)]
    stages: Dict[str, int] = {}
    parts: Dict[str, int] = {}
    for rec in records:
        stage = str(rec.get("stage") or "received")
        stages[stage] = stages.get(stage, 0) + 1
        for part in rec.get("parts") or []:
            if isinstance(part, Mapping):
                status = str(part.get("status") or "unknown")
                parts[status] = parts.get(status, 0) + 1
    open_records = [rec for rec in records
                    if str(rec.get("stage")) not in il.TERMINAL]
    no_gain = sorted(str(rec.get("id")) for rec in open_records
                     if ig.glm_gain_problems(rec))
    never_run = sorted(str(rec.get("id")) for rec in open_records
                       if not rec.get(il.GLM_USE_FIELD))
    by_disposition: Dict[str, int] = {decision: 0 for decision in il.DISPOSITIONS}
    no_disposition: List[str] = []
    for rec in open_records:
        data_ = rec.get(il.DISPOSITION_FIELD)
        decision = str(data_.get("decision") or "") if isinstance(data_, Mapping) else ""
        if ig.disposition_problems(rec):
            no_disposition.append(str(rec.get("id")))
        elif decision in by_disposition:
            by_disposition[decision] += 1
    return {
        "records": len(records),
        "stages": stages,
        "open": len(open_records),
        "with_studies": _count(records, "studies"),
        "with_measured": _count(records, "measured"),
        "with_acceptance": _count(records, "acceptance"),
        "with_glm_use": _count(records, "glm_use"),
        "with_gain": sum(1 for rec in records
                         if not ig.glm_gain_problems(rec)),
        "parts": parts,
        "no_gain": no_gain,
        "holds": not no_gain,
        "never_run": never_run,
        "never_run_pinned": INTAKE_NEVER_RUN,
        "never_run_holds": len(never_run) == INTAKE_NEVER_RUN,
        "by_disposition": by_disposition,
        "no_disposition": sorted(no_disposition),
        "disposition_holds": not no_disposition,
    }
