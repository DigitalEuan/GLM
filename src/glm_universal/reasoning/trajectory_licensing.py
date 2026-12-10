"""Trajectory licensing: a tag for every step, from the register's own admission
test -- the declared set M1 of ``CONVERSATION_LICENSING_STUDY.md`` §2.

What this is
------------
The supplied material (`conversation_experiment`, EXT 5) tags each step of a
reasoning chain with one of four licences -- ``registered``, ``typed_relation``,
``derived``, ``unlicensed`` -- and reports ``unlicensed transitions: 0`` and
``fully licensed: True`` on its own trajectories.  It cannot report anything
else, and the reason is one line of its own code: the ``registered`` check
(``session.resolve(n_to)`` succeeds) is asked **first**, and every node of its
trajectories was put there by the same ``session.resolve`` call a few lines
earlier, so ``registered`` is true by construction and ``unlicensed`` is
unreachable.  A gate that cannot fail is not a gate.

So this module does not re-run the material's tagger.  It states the same four
tags over a **declared set of chains** and asks the register's own admission
test for each step, in the order that can refuse:

* the target is not a carrier the register holds -> ``unlicensed``, cause
  ``register-refuses:<name>``;
* the step claims a typed relation and the machine's own equation check
  (`reasoning.verifier.verify_expression_pair`) does not admit it ->
  ``unlicensed``, cause ``relation-not-admitted:<from>:<to>``;
* the step claims a derivation and no path from a chain to a verified plan step
  exists in this package -> ``unlicensed``, cause ``derivation-untestable:<from>:<to>``
  (the tag stays in the vocabulary; the declared set records that it cannot be
  admitted here rather than pretending it was);
* otherwise the step is licensed: ``typed_relation`` where a relation was
  claimed and admitted, ``registered`` where the step is a plain lookup.

Strict mode withdraws every step after the first one that is not licensed, which
is the L2 groundwork the declaration names; M1 reads the tags and the demotions
by cause.

*Created 7 December 2026 (CONVERSATION_LICENSING_STUDY.md §2, M1: the declared
chains, their tags and their demotions by cause.  7 December 2026: the declared
set and its tags taken; the supplied tagger's unreachable ``unlicensed``
recorded in §4.1 of that study.)*

*Last altered 7 December 2026 (M4 and M5 read under both rules: the declared
``midpoint-exact`` rule and the supplied proposer's own ``nearest-held`` rule,
so the study can say which one the supplied claim rests on; M2's amendment
settled and re-read — every demotion carries a stated cause, the withdrawal
naming the refusal that stopped the chain and the refusal naming the register's
own cause.)*
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "REGISTERED", "TYPED_RELATION", "DERIVED", "UNLICENSED", "TAGS",
    "Step", "Chain", "Licence", "ChainReading", "CHAINS",
    "held", "tag_of", "licence_of", "read_chain", "walk", "read_out",
    "measure", "report", "Proposal", "propose", "proposals", "m4_m5",
    "EXACT", "NEAREST", "RULES",
]

#: The four licences the supplied material names.
REGISTERED = "registered"
TYPED_RELATION = "typed_relation"
DERIVED = "derived"
UNLICENSED = "unlicensed"
TAGS: Tuple[str, ...] = (REGISTERED, TYPED_RELATION, DERIVED, UNLICENSED)

#: The claim a step makes, and so the test its licence is put to.
LOOKUP = "lookup"
RELATION = "relation"
DERIVATION = "derivation"

#: The two rules M4 and M5 are read under (declared 7 December 2026, after M4's
#: first reading and before the second was taken).  ``EXACT`` is this round's
#: declaration: a proposal is a coordinate, admitted only where the register
#: holds that coordinate.  ``NEAREST`` is the supplied proposer's own rule
#: (``glm_experiments_v3.py``, ``MissingNodeProposer``): take the midpoint, then
#: propose the *nearest held carrier* to it as the fill-in candidate.  The two
#: disagree on exactly the point the supplied claim turns on, so both are read.
EXACT = "midpoint-exact"
NEAREST = "nearest-held"
RULES: Tuple[str, ...] = (EXACT, NEAREST)


@dataclass(frozen=True)
class Step:
    """One transition of a chain: a source carrier, a target name, a claim."""

    source: str
    target: str
    claim: str = LOOKUP


@dataclass(frozen=True)
class Chain:
    """One declared chain: a name, the question it answers, its steps."""

    name: str
    question: str
    steps: Tuple[Step, ...]


#: The declared set, written before it was measured (D13).  Its contrast is
#: declared too: three chains the strict mode leaves whole, four it demotes, one
#: of each cause it can give.
CHAINS: Tuple[Chain, ...] = (
    Chain("lookup", "what is the carrier force is read against?",
          (Step("force", "energy"),)),
    Chain("lookups", "does the chain of two held carriers stay whole?",
          (Step("force", "pressure"), Step("pressure", "energy"))),
    Chain("typed-admitted", "is a claimed relation between force and weight admitted?",
          (Step("force", "weight", RELATION),)),
    Chain("typed-refused", "is a claimed relation between energy and torque admitted?",
          (Step("energy", "torque", RELATION),)),
    Chain("absent", "what does a step to a name the register does not hold licence?",
          (Step("force", "flux"),)),
    Chain("derivation", "does a claimed derivation reach a verified plan step?",
          (Step("force", "momentum", DERIVATION),)),
    Chain("mixed", "what does strict mode do after a step it cannot licence?",
          (Step("force", "pressure"), Step("pressure", "flux"),
           Step("flux", "energy"))),
)


@dataclass(frozen=True)
class Licence:
    """The tag a step got, and the cause it got it for."""

    step_index: int
    source: str
    target: str
    tag: str
    cause: str


@dataclass(frozen=True)
class ChainReading:
    """One chain as licensing reads it: tags in order, and what strict mode does."""

    name: str
    question: str
    licences: Tuple[Licence, ...]
    unlicensed: Tuple[int, ...]          # step indices that are not licensed
    withdrawn: Tuple[str, ...]           # targets strict mode stops before
    untouched: bool

    def as_dict(self) -> Dict[str, object]:
        return {
            "name": self.name,
            "tags": [licence.tag for licence in self.licences],
            "causes": [licence.cause for licence in self.licences],
            "unlicensed": list(self.unlicensed),
            "withdrawn": list(self.withdrawn),
            "untouched": self.untouched,
        }


def _session():
    """The register session the admission test is asked of."""
    from ..runtime import GeometricSession
    return GeometricSession()


def held(session, name: str) -> bool:
    """Does the register hold this name as a carrier?"""
    try:
        session.resolve(name)
    except Exception:                     # SolverError and its relatives
        return False
    return True


def _relation_admitted(source: str, target: str) -> bool:
    from . import verifier
    return bool(verifier.verify_expression_pair(source, target).holds)


def tag_of(step: Step, session=None) -> Tuple[str, str]:
    """The tag a step earns and the cause, from the register's own tests."""
    session = _session() if session is None else session
    if not held(session, step.target):
        return UNLICENSED, f"register-refuses:{step.target}"
    if step.claim == RELATION:
        if _relation_admitted(step.source, step.target):
            return TYPED_RELATION, f"relation-admitted:{step.source}:{step.target}"
        return UNLICENSED, f"relation-not-admitted:{step.source}:{step.target}"
    if step.claim == DERIVATION:
        return UNLICENSED, f"derivation-untestable:{step.source}:{step.target}"
    return REGISTERED, f"register-holds:{step.target}"


def licence_of(step: Step, session=None, index: int = 0) -> Licence:
    """One step's licence at a known position; :func:`read_chain` numbers them."""
    tag, cause = tag_of(step, session)
    return Licence(index, step.source, step.target, tag, cause)


def read_chain(chain: Chain, session=None) -> ChainReading:
    """Tag every step, and let strict mode withdraw what follows a step it refuses."""
    session = _session() if session is None else session
    licences = [licence_of(step, session, index)
                for index, step in enumerate(chain.steps)]
    unlicensed = tuple(l.step_index for l in licences if l.tag == UNLICENSED)
    withdrawn: Tuple[str, ...] = ()
    if unlicensed:
        withdrawn = tuple(step.target for step in chain.steps[unlicensed[0] + 1:])
    return ChainReading(name=chain.name, question=chain.question,
                        licences=tuple(licences), unlicensed=unlicensed,
                        withdrawn=withdrawn, untouched=not unlicensed)


@dataclass(frozen=True)
class Answer:
    """What one mode answers for a chain: the steps it took, and the reading.

    Loose mode takes every step on trust, so it answers the chain's end carrier
    whenever the register holds it.  Strict mode answers only a chain in which
    every step is licensed; where one is not, it refuses and names the step.
    """

    chain: str
    mode: str                    # "loose" | "strict"
    status: str                  # "answered" | "refused"
    text: str                    # the answer's bytes, as the study quotes them
    refused_at: Optional[int] = None
    refused_step: str = ""       # "2: pressure -> flux (register-refuses:flux)"

    def as_dict(self) -> Dict[str, object]:
        return {"chain": self.chain, "mode": self.mode, "status": self.status,
                "text": self.text, "refused_at": self.refused_at,
                "refused_step": self.refused_step}


def _reading(session, name: str) -> str:
    """The carrier's own reading: its name and the exact squared norm."""
    from . import metric
    obj = session.resolve(name)
    vec = metric.as_exact_vector(obj.carrier)
    norm = sum((Fraction(v) * Fraction(v) for v in vec), Fraction(0))
    return f"{name} |v|^2 = {norm.numerator}/{norm.denominator}"


def walk(chain: Chain, mode: str, session=None,
         reading: Optional[ChainReading] = None) -> Answer:
    """Answer a chain in ``loose`` mode (every step on trust) or ``strict``.

    The text is built the same way in both modes, so an all-licensed chain's
    two answers compare byte for byte and a difference means licensing moved
    something it should not have (M2's control).
    """
    session = _session() if session is None else session
    reading = read_chain(chain, session) if reading is None else reading
    lines: List[str] = []
    for licence in reading.licences:
        lines.append(f"step {licence.step_index + 1}: {licence.source} -> "
                     f"{licence.target} ({licence.tag})")
    if mode == "strict" and reading.unlicensed:
        bad = reading.licences[reading.unlicensed[0]]
        name = (f"{bad.step_index + 1}: {bad.source} -> {bad.target} "
                f"({bad.cause})")
        return Answer(chain=chain.name, mode=mode, status="refused",
                      text="\n".join(lines + [f"refused at step {name}"]),
                      refused_at=bad.step_index, refused_step=name)
    if mode != "strict" and mode != "loose":
        raise ValueError(f"walk: mode must be 'loose' or 'strict', got {mode!r}")
    end = chain.steps[-1].target if chain.steps else ""
    if not end or not held(session, end):
        return Answer(chain=chain.name, mode=mode, status="refused",
                      text="\n".join(lines + [f"no answer: {end} is not held"]),
                      refused_at=None,
                      refused_step=f"end {end} is not held" if end else "")
    lines.append(f"answer: {_reading(session, end)}")
    return Answer(chain=chain.name, mode=mode, status="answered",
                  text="\n".join(lines))


def read_out(session=None) -> Dict[str, object]:
    """M2 and M3: the control, the demoted steps, and the answers given up."""
    session = _session() if session is None else session
    readings = {chain.name: read_chain(chain, session) for chain in CHAINS}
    strict = {chain.name: walk(chain, "strict", session, readings[chain.name])
              for chain in CHAINS}
    loose = {chain.name: walk(chain, "loose", session, readings[chain.name])
             for chain in CHAINS}

    control = [name for name, reading in readings.items()
               if reading.untouched]
    identical = [name for name in control
                 if strict[name].text == loose[name].text]
    #  M2: no more, and no fewer.  The demoted steps are read off the strict
    #  answer's withdrawal, and the licensed set off the tags, so the two are
    #  compared rather than one standing for the other.
    excess: List[str] = []          # a licensed step demoted with no cause at all
    unreachable: List[str] = []     # a licensed step withdrawn after an earlier refusal
    missing: List[str] = []         # an unlicensed step that escaped the demotion
    for chain in CHAINS:
        reading = readings[chain.name]
        licensed = {l.step_index for l in reading.licences
                    if l.tag != UNLICENSED}
        answer = strict[chain.name]
        withdrawn = {i for i in range(len(chain.steps))
                     if answer.refused_at is not None
                     and i > answer.refused_at}
        if answer.refused_at is not None:
            withdrawn.add(answer.refused_at)
        for index in withdrawn & licensed:
            #  Licensed, yet demoted.  It is one thing if the refusal before it
            #  is stated (the chain cannot be walked past an unlicensed step,
            #  so the step is unreachable), and another if it is demoted with
            #  no cause at all.  The two are counted apart, since M2's "no more"
            #  clause is exactly the claim that the second never happens.
            if answer.refused_at is not None and index > answer.refused_at:
                unreachable.append(f"{chain.name}:{index}")
            else:
                excess.append(f"{chain.name}:{index}")
        for index in reading.unlicensed:
            if index not in withdrawn:
                missing.append(f"{chain.name}:{index}")

    #  M2's amendment, settled 7 December 2026: every demotion has a stated
    #  cause and no unlicensed step escapes.  Read as the list of steps a chain
    #  does not walk to, each with the cause that stopped it, so the clause is
    #  checked rather than asserted: an unlicensed step states the register's
    #  own cause, and a licensed step withdrawn behind a refusal states the
    #  refusal -- which must itself be a demotion, carrying its own cause.
    demotions: List[Dict[str, object]] = []
    for chain in CHAINS:
        reading = readings[chain.name]
        by_index = {l.step_index: l for l in reading.licences}
        for index in reading.unlicensed:
            licence = by_index[index]
            demotions.append({"chain": chain.name, "step": index,
                              "target": licence.target, "tag": licence.tag,
                              "cause": licence.cause})
        answer = strict[chain.name]
        if answer.refused_at is None:
            continue
        bad = by_index[answer.refused_at]
        for index in range(answer.refused_at + 1, len(chain.steps)):
            licence = by_index[index]
            if licence.tag == UNLICENSED:
                continue
            demotions.append({"chain": chain.name, "step": index,
                              "target": licence.target, "tag": licence.tag,
                              "cause": f"unreachable-after:{bad.step_index}:"
                                       f"{bad.cause}"})
    stated = {f"{d['chain']}:{d['step']}" for d in demotions
              if not str(d["cause"]).startswith("unreachable-after:")}
    unstated: List[str] = []
    for demotion in demotions:
        cause = str(demotion["cause"])
        if not cause.startswith("unreachable-after:"):
            continue
        _, ref, original = cause.split(":", 2)
        key = f"{demotion['chain']}:{ref}"
        if key not in stated or not any(
                f"{other['chain']}:{other['step']}" == key
                and other["cause"] == original for other in demotions):
            unstated.append(f"{demotion['chain']}:{demotion['step']}")

    given_up: List[Dict[str, object]] = []
    unnamed: List[str] = []
    for chain in CHAINS:
        strict_answer = strict[chain.name]
        loose_answer = loose[chain.name]
        if loose_answer.status != "answered":
            continue
        if strict_answer.status == "answered":
            continue
        given_up.append({"chain": chain.name,
                         "answer": loose_answer.text.splitlines()[-1],
                         "refused_at": strict_answer.refused_at,
                         "refused_step": strict_answer.refused_step})
        if (strict_answer.refused_at is None
                or not strict_answer.refused_step
                or "(" not in strict_answer.refused_step):
            unnamed.append(chain.name)
    return {
        "control": control,
        "control_identical": identical,
        "m2_holds": (identical == control and not excess and not missing),
        "m2_exact": (identical == control and not excess and not missing
                     and not unreachable),
        "excess": excess,
        "unreachable": unreachable,
        "missing": missing,
        "demotions": demotions,
        "unstated": unstated,
        "m2_amended": (identical == control and not excess and not missing
                       and not unstated),
        "given_up": given_up,
        "unnamed": unnamed,
        "m3_holds": bool(given_up) and not unnamed,
        "answers": {name: {"strict": strict[name].as_dict(),
                           "loose": loose[name].as_dict()} for name in strict},
    }


def measure(session=None) -> Dict[str, object]:
    """M1: the tags of the declared set, the demotions by cause, and the marks."""
    session = _session() if session is None else session
    readings = [read_chain(chain, session) for chain in CHAINS]
    demoted = [r.name for r in readings if not r.untouched]
    untouched = [r.name for r in readings if r.untouched]
    by_chain = {r.name: r.as_dict() for r in readings}
    causes: Dict[str, int] = {}
    for reading in readings:
        for licence in reading.licences:
            if licence.tag == UNLICENSED:
                causes[licence.cause] = causes.get(licence.cause, 0) + 1
    tags: Dict[str, int] = {tag: 0 for tag in TAGS}
    for reading in readings:
        for licence in reading.licences:
            tags[licence.tag] = tags.get(licence.tag, 0) + 1
    return {
        "chains": len(readings),
        "steps": sum(len(r.licences) for r in readings),
        "tags": tags,
        "demoted": demoted,
        "untouched": untouched,
        "causes": dict(sorted(causes.items())),
        "withdrawn": {r.name: list(r.withdrawn) for r in readings if r.withdrawn},
        "by_chain": by_chain,
        "m1_demotes": bool(demoted),
        "m1_untouched": bool(untouched),
        "m1_holds": bool(demoted) and bool(untouched),
        "m2": read_out(session),
        "m4_m5": m4_m5(session),
    }


def m2_m3(session=None) -> Dict[str, object]:
    """M2 and M3 alone, for the tests that read only those marks."""
    out = read_out(session)
    return {"m2_holds": out["m2_holds"], "m2_exact": out["m2_exact"],
            "m2_amended": out["m2_amended"],
            "m3_holds": out["m3_holds"],
            "control": out["control"], "control_identical": out["control_identical"],
            "excess": out["excess"], "unreachable": out["unreachable"],
            "missing": out["missing"], "demotions": out["demotions"],
            "unstated": out["unstated"],
            "given_up": out["given_up"],
            "unnamed": out["unnamed"], "answers": out["answers"]}


def report(result: Optional[Dict[str, object]] = None) -> str:
    """The measurement as the lines the study quotes."""
    r = measure() if result is None else result
    lines = [f"chains {r['chains']}, steps {r['steps']}"]
    lines.append("tags " + ", ".join(f"{k} {v}" for k, v in r["tags"].items()))
    lines.append(f"demoted {len(r['demoted'])} ({', '.join(r['demoted'])})")
    lines.append(f"untouched {len(r['untouched'])} ({', '.join(r['untouched'])})")
    for cause, count in r["causes"].items():
        lines.append(f"  cause {cause}: {count}")
    return "\n".join(lines)


# -- the missing-node proposer (M4, M5) -----------------------------------

def _coordinate(name: str, session=None
                ) -> Optional[Tuple[Fraction, ...]]:
    """A held carrier's exact 24 coordinates, or ``None`` where none is held."""
    from . import metric
    session = _session() if session is None else session
    try:
        obj = session.resolve(name)
    except Exception:
        return None
    return tuple(Fraction(v) for v in metric.as_exact_vector(obj.carrier))


def _midpoint(a: Sequence[Fraction], b: Sequence[Fraction]
              ) -> Tuple[Fraction, ...]:
    """The declared rule: half way between the two carriers, exactly."""
    return tuple((Fraction(x) + Fraction(y)) / 2 for x, y in zip(a, b))


def _distance2(a: Sequence[Fraction], b: Sequence[Fraction]) -> Fraction:
    return sum(((Fraction(x) - Fraction(y)) ** 2 for x, y in zip(a, b)),
               Fraction(0))


def _register(session=None) -> Tuple[Tuple[str, Tuple[Fraction, ...]], ...]:
    """The register's carrier set, its coordinates read through the register.

    The names come from ``address_table.carriers()``, but each name's
    coordinates come from ``session.resolve`` -- the same path the proposed
    endpoints are read on.  Reading the table's own vectors instead compares two
    renderings of a carrier rather than two carriers, which is what made the
    first version of this test refuse the source carrier's own coordinate.
    """
    from . import address_table
    session = _session() if session is None else session
    out: List[Tuple[str, Tuple[Fraction, ...]]] = []
    for _domain, name, _vec in address_table.carriers():
        coordinate = _coordinate(name, session)
        if coordinate is not None:
            out.append((name, coordinate))
    return tuple(out)


@dataclass(frozen=True)
class Proposal:
    """A proposed carrier for an unlicensed transition, and the register's verdict.

    The proposal is a *coordinate*: half way between the two endpoint carriers,
    or the source carrier where the target has none to meet half way.  Under
    the declared ``midpoint-exact`` rule it is admitted only if the register
    already holds a carrier at exactly that coordinate -- which makes an
    admitted proposal a lookup, not an invention -- and refused with the
    coordinates it fails on.  Under the supplied ``nearest-held`` rule the
    proposal *is* the nearest held carrier, so it is admitted by construction,
    with the distance from the midpoint it was chosen to fill.
    """

    chain: str
    step_index: int
    source: str
    target: str
    coordinate: Tuple[Fraction, ...]   # the midpoint, or the source where none
    verdict: str                       # "admitted" | "refused" | "not-expressible"
    cause: str
    carrier: str                       # held name at that coordinate, or nearest
    difference: Tuple[int, ...]        # coordinate indices the proposal fails on
    distance2: Optional[Fraction]      # from the midpoint; None where not expressible
    rule: str = EXACT

    def as_dict(self) -> Dict[str, object]:
        distance = ("n/a" if self.distance2 is None else
                    f"{self.distance2.numerator}/{self.distance2.denominator}")
        return {"chain": self.chain, "step": self.step_index,
                "source": self.source, "target": self.target,
                "rule": self.rule,
                "verdict": self.verdict, "cause": self.cause,
                "carrier": self.carrier,
                "difference": list(self.difference),
                "distance2": distance}


def propose(chain_name: str, step_index: int, source: str, target: str,
            session=None, register=None, rule: str = EXACT) -> Proposal:
    """Propose a carrier for one unlicensed transition, and test it.

    ``rule`` is :data:`EXACT` (this round's declaration: admitted only at the
    exact coordinate) or :data:`NEAREST` (the supplied proposer's rule: propose
    the nearest held carrier to the midpoint, which needs both endpoints).
    """
    if rule not in RULES:
        raise ValueError(f"propose: rule must be one of {RULES}, got {rule!r}")
    session = _session() if session is None else session
    rows = _register(session) if register is None else register
    v_from = _coordinate(source, session)
    v_to = _coordinate(target, session)
    if v_from is None:
        return Proposal(chain_name, step_index, source, target, (), "refused",
                        f"no-source-carrier:{source}", "", (), Fraction(0), rule)
    if rule == NEAREST and v_to is None:
        #  The supplied rule takes the midpoint of two vectors, so a transition
        #  to a name the register does not hold has no proposal under it.  This
        #  is said rather than patched with a fallback of this round's making.
        return Proposal(chain_name, step_index, source, target, (),
                        "not-expressible", f"no-target-vector:{target}",
                        "", (), None, rule)
    coordinate = v_from if v_to is None else _midpoint(v_from, v_to)
    if rule == NEAREST:
        nearest_name, nearest_vec = min(
            rows, key=lambda row: (_distance2(coordinate, row[1]), row[0]))
        difference = tuple(i for i in range(len(coordinate))
                           if coordinate[i] != nearest_vec[i])
        return Proposal(chain_name, step_index, source, target, coordinate,
                        "admitted", f"nearest-held-at-midpoint:{nearest_name}",
                        nearest_name, difference,
                        _distance2(coordinate, nearest_vec), rule)
    for name, vec in rows:
        if vec == coordinate:
            return Proposal(chain_name, step_index, source, target, coordinate,
                            "admitted", f"register-holds-at-coordinate:{name}",
                            name, (), Fraction(0), rule)
    nearest_name, nearest_vec = min(
        rows, key=lambda row: (_distance2(coordinate, row[1]), row[0]))
    difference = tuple(i for i in range(len(coordinate))
                       if coordinate[i] != nearest_vec[i])
    return Proposal(chain_name, step_index, source, target, coordinate,
                    "refused",
                    f"no-carrier-at-coordinate:{len(difference)}-coordinates-differ",
                    nearest_name, difference, _distance2(coordinate, nearest_vec),
                    rule)


def proposals(session=None, register=None,
              rule: str = EXACT) -> Tuple[Proposal, ...]:
    """One proposal for every unlicensed step of the declared set."""
    session = _session() if session is None else session
    rows = _register(session) if register is None else register
    out: List[Proposal] = []
    for chain in CHAINS:
        reading = read_chain(chain, session)
        for index in reading.unlicensed:
            step = chain.steps[index]
            out.append(propose(chain.name, index, step.source, step.target,
                               session, rows, rule))
    return tuple(out)


def _reading_of(rule: str, session, rows) -> Dict[str, object]:
    """M4 and M5 as one rule reads them."""
    props = proposals(session, rows, rule)
    made = [p for p in props if p.verdict != "not-expressible"]
    admitted = [p for p in made if p.verdict == "admitted"]
    refused = [p for p in made if p.verdict == "refused"]
    #  M4's two failures, named: a refusal with no coordinate, and an
    #  admission whose carrier the register does not hold (accepted because it
    #  was proposed).  Under ``NEAREST`` the second is what the rule promises --
    #  the nearest *held* carrier -- so an admitted carrier the register holds is
    #  a lookup under either rule, and no admission is a new carrier.
    unnamed = [f"{p.chain}:{p.step_index}" for p in refused if not p.difference]
    unheld = [f"{p.chain}:{p.step_index}:{p.carrier}" for p in admitted
              if not held(session, p.carrier)]
    return {
        "rule": rule,
        "total": len(props),
        "made": len(made),
        "admitted": len(admitted),
        "refused": len(refused),
        "not_expressible": [f"{p.chain}:{p.step_index}" for p in props
                            if p.verdict == "not-expressible"],
        "admitted_list": [f"{p.chain}:{p.step_index}" for p in admitted],
        "refused_list": [f"{p.chain}:{p.step_index}" for p in refused],
        "carriers": [p.carrier for p in admitted],
        "unnamed": unnamed,
        "unheld": unheld,
        "m4_holds": bool(made) and not unnamed and not unheld,
        "m5_holds": bool(made) and len(admitted) + len(refused) == len(made)
                    and not unheld,
        "proposals": [p.as_dict() for p in props],
    }


def m4_m5(session=None, register=None) -> Dict[str, object]:
    """M4: every proposal reaches a verdict.  M5: the count, and the check.

    Both readings are kept: the declared ``midpoint-exact`` rule at the top
    level (so nothing that read this function before moves), and the supplied
    proposer's own ``nearest-held`` rule beside it in ``readings``.
    """
    session = _session() if session is None else session
    rows = _register(session) if register is None else register
    readings = {rule: _reading_of(rule, session, rows) for rule in RULES}
    out = dict(readings[EXACT])
    out["readings"] = readings
    out["m4_holds_supplied"] = readings[NEAREST]["m4_holds"]
    out["m5_holds_supplied"] = readings[NEAREST]["m5_holds"]
    return out


if __name__ == "__main__":
    print(report())
