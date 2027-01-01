#!/usr/bin/env python3
"""``GLM.py`` -- the command-line entry point for the Geometric Language Machine.

A thin shell over :mod:`glm_universal.runtime`.  Everything substantive happens
there: parsing, the session, the Three Column Thinking trace, the script
verification.  This file owns argument parsing, presentation, and exit codes.

The shape of the surface
-------------------------
Two operating modes:

* **batch** -- one or more ``-q QUERY`` flags or a ``--query-file PATH`` file
  of newline-separated queries.  Each query is parsed, solved, traced, and
  printed.  Exit code 0 if every query solved; 1 if any did not or was
  malformed; 2 if the invocation itself was a usage error.
* **interactive** -- ``--interactive`` opens a REPL on ``source`` (stdin by
  default).  Meta-commands start with ``:`` and adjust the session state
  without restarting it.  Plain lines are queries.  EOF or ``:quit`` ends
  the session.

Three columns
-------------
A trace has three columns -- language, exact mathematics, and an executable
script -- plus the expected key/value claims that the script re-derives.  The
``-c`` flag selects which columns to print; default is ``1,2``.

Formats
-------
``text`` (the default) is human-readable.  ``json`` is the trace's own
``as_dict`` payload, with ``column1_language`` and ``column2_mathematics``
keys.  ``markdown`` renders the trace as a Markdown table.  ``--export-trace
PATH`` writes the trace to disk; the suffix ``.md``, ``.json`` or ``.py``
chooses what gets written.  Several traces under one ``--export-trace`` of
``.json`` suffix are written as a JSON list.

Verification
------------
``--verify-tct`` runs column 3 in a fresh interpreter and reports whether it
reproduced column 2.  ``--check-script-exactness`` AST-scans every generated
script and refuses to ship one that contains a float literal, a ``float()``
call, or an RNG import.

The common result model
-----------------------
``-q QUERY --result`` (Phase 171, ``studies/EVIDENCE_IN_USE_STUDY.md``) prints
each answer, or refusal, read into the one result model of Phase 169
(:mod:`glm_universal.runtime.evidence`) as a JSON list; with ``--verify-tct``
column 3 is replayed and the field ``replayed`` says whether it verified.  The
reading changes no answer.  Phase 566 (``studies/EVIDENCE_CLI_RESULT_STUDY.md``)
extends the same reading to ``--ask``, ``--converse``, ``--steps``,
``--python`` and ``--reverse``.

*Last altered 1 January 2027 (Phase 567 review: the five `--result` branches share one helper `_print_cli_results`; behavior unchanged).*
*Last altered 1 January 2027 (Phase 566: `--result` covers the five remaining command-line modes through `runtime/evidence_cli.py`; default output and every answer unchanged).*

*Last altered 29 December 2026 (T8 batch 36: the interactive surface sends each question through the same router as `-q`, so phrased toolbox answers -- the analogy pilot among them -- answer in the REPL; its summary line says `ok  routed` for a surface with no three-column trace).*

*Last altered 16 December 2026 (Phase 304 review: `-q` and `--ask` ask `reasoning.nl_composition` before the typed planner, so a meaning the harvest holds is answered from the default command line as well as from the router and `--result`).*

*Last altered 14 November 2026 (platform round, P5 the chat surface: the query is echoed once, `:kinds` lists the declared readings, and a refusal says so -- `studies/CHAT_SURFACE_STUDY.md`; Phase 188 adds the second refusal hint, naming `:domains` when a question resolves to a real kind and no register names what it asks about).*

*Last altered 20 October 2026 (Phase 173: `--converse` says when a reply is late -- its question closed by the window; Phase 171: ``--result``).*

Invariants, inherited from :mod:`glm_universal`
-----------------------------------------------
Exact arithmetic (``int`` / ``fractions.Fraction``), no randomness, standard
library plus :mod:`glm_universal` only.  An AST scan in the test suite
asserts the same for this file.
"""

from __future__ import annotations

import argparse
import ast
import io
import json
import os
import re
import sys
from pathlib import Path
from typing import (Any, Dict, Iterable, List, Optional, Sequence, TextIO,
                    Tuple)

# The package lives one directory below this script.  Insert the parent
# (the repo root) so a fresh interpreter finds ``glm_universal`` on its
# ``sys.path`` even when invoked from elsewhere.
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from glm_universal.runtime import (DOMAINS, KINDS, GeometricSession,
                                    QueryError, SolverError, build_trace,
                                    package_root, script_is_exact,
                                    trace_to_markdown, verify_trace)
from glm_universal.runtime.tct_engine import TCTError, ThreeColumnTrace

__all__ = ["main", "build_parser"]


# ===========================================================================
# 1.  OUTPUT WRITER -- a thin buffer with column-aware line emission
# ===========================================================================

class Out:
    """A small wrapper that lets tests substitute a :class:`io.StringIO`."""

    def __init__(self, stream: Optional[TextIO] = None) -> None:
        self._stream = stream if stream is not None else sys.stdout

    def write(self, text: str) -> None:
        self._stream.write(text)

    def line(self, text: str = "") -> None:
        self._stream.write(text + "\n")

    def rule(self, char: str = "-", width: int = 72) -> None:
        self.line(char * width)


# ===========================================================================
# 2.  COLUMN RENDERING
# ===========================================================================

#: Human-readable names for the three columns, in order.
COLUMN_NAMES = ("Column 1 -- Language", "Column 2 -- Exact mathematics",
                "Column 3 -- executable script")


def _parse_columns(spec: str) -> Tuple[int, ...]:
    """Parse ``-c 1,2`` into a tuple of column indices, validated.

    Returns a sorted tuple of indices in ``{1, 2, 3}``.  Raises
    :class:`ValueError` on anything else, which the caller turns into exit
    code 2 (usage error).
    """
    if not spec:
        return (1, 2)
    parts = spec.split(",")
    out: List[int] = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if not p.isdigit():
            raise ValueError(f"bad column {p!r}: not an integer")
        n = int(p)
        if n not in (1, 2, 3):
            raise ValueError(f"bad column {n}: must be 1, 2, or 3")
        out.append(n)
    if not out:
        return (1, 2)
    return tuple(sorted(set(out)))


def _render_text(out: Out, trace: ThreeColumnTrace,
                 columns: Sequence[int]) -> None:
    """Default text rendering: a header per included column."""
    out.line(f"QUERY   {trace.query}")
    out.line(f"KIND    {trace.kind}")
    out.line(f"ANSWER  {trace.answer}")
    for n in columns:
        out.line("")
        out.line(COLUMN_NAMES[n - 1])
        if n == 1:
            for i, line in enumerate(trace.language, 1):
                out.line(f"  {i}. {line}")
        elif n == 2:
            for i, line in enumerate(trace.mathematics, 1):
                out.line(f"  {i}. {line}")
        else:
            out.line(trace.script)
    if trace.verdict is not None:
        out.line("")
        _render_verdict(out, trace)


def _render_verdict(out: Out, trace: ThreeColumnTrace) -> None:
    v = trace.verdict
    flag = "True" if v.verified else "False"
    out.line(f"VERIFIED          {flag}")
    if not v.executed:
        out.line(f"NOT EXECUTED      {v.stderr_tail}")
    elif v.returncode != 0:
        out.line(f"EXIT CODE         {v.returncode}")
    if v.mismatches:
        out.line(f"MISMATCHES        {len(v.mismatches)}")
        for key, exp, got in v.mismatches:
            out.line(f"  {key}: expected={exp!r} observed={got!r}")
    if v.missing_keys:
        out.line(f"MISSING KEYS      {list(v.missing_keys)}")


def _render_markdown(out: Out, trace: ThreeColumnTrace,
                     columns: Sequence[int]) -> None:
    """Render the trace as a Markdown table -- one row per step."""
    out.line("# Three Column Thinking")
    out.line("")
    out.line(f"**Query.** `{trace.query}`  ")
    out.line(f"**Kind.** `{trace.kind}`  ")
    out.line(f"**Answer.** `{trace.answer}`  ")
    out.line("")
    header = "| # | Step |"
    sep = "|---|---|"
    if 2 in columns and 3 not in columns:
        header = "| # | Step | Mathematics |"
        sep = "|---|---|---|"
    elif 2 in columns and 3 in columns:
        header = "| # | Step | Mathematics | Script |"
        sep = "|---|---|---|---|"
    elif 1 in columns and 3 in columns and 2 not in columns:
        header = "| # | Step | Script |"
        sep = "|---|---|---|"
    elif 3 in columns and 1 not in columns and 2 not in columns:
        header = "| # | Script |"
        sep = "|---|---|"
    else:
        header = "| # | Step |"
        sep = "|---|---|"
    out.line(header)
    out.line(sep)
    for i in range(max(len(trace.language), len(trace.mathematics), 1)):
        cells = [str(i + 1)]
        if 1 in columns:
            cells.append(_cell_escape(trace.language[i] if i <
                                      len(trace.language) else ""))
        if 2 in columns and ("Mathematics" in header):
            cells.append(_cell_escape(trace.mathematics[i] if i <
                                      len(trace.mathematics) else ""))
        if 3 in columns and ("Script" in header):
            # The script is one big block; show it once on row 1.
            snippet = trace.script if i == 0 else ""
            cells.append(_cell_escape(snippet))
        out.line("| " + " | ".join(cells) + " |")
    if trace.verdict is not None:
        out.line("")
        out.line(f"**Verified.** `{trace.verified}`")


def _cell_escape(text: str) -> str:
    """Escape pipe characters so a Markdown table cell does not break."""
    if text is None:
        return ""
    return str(text).replace("\n", " ").replace("|", r"\|")


def _render_json(trace: ThreeColumnTrace) -> str:
    """The trace as a JSON string, with script included when present."""
    return json.dumps(trace.as_dict(include_script=True), indent=2,
                      sort_keys=False)


# ===========================================================================
# 3.  EXPORT
# ===========================================================================

def _write_export(target: Path, trace: ThreeColumnTrace,
                  traces: List[ThreeColumnTrace]) -> None:
    """Write a trace to disk according to the suffix of ``target``.

    ``.md``  -- the markdown rendering.
    ``.json``-- the JSON ``as_dict`` payload, or a list if ``traces`` has more.
    ``.py``  -- the column 3 script source.
    """
    suffix = target.suffix.lower()
    target.parent.mkdir(parents=True, exist_ok=True)
    if suffix == ".md":
        target.write_text(trace_to_markdown(trace), encoding="utf-8")
    elif suffix == ".json":
        if len(traces) > 1:
            payload = [t.as_dict(include_script=True) for t in traces]
        else:
            payload = trace.as_dict(include_script=True)
        target.write_text(json.dumps(payload, indent=2, sort_keys=False),
                          encoding="utf-8")
    elif suffix == ".py":
        target.write_text(trace.script, encoding="utf-8")
    else:
        # Unknown suffix -- default to text, but write something rather than
        # silently dropping the request.
        target.write_text(trace_to_markdown(trace), encoding="utf-8")


# ===========================================================================
# 4.  BATCH MODE
# ===========================================================================

def _solve_one(session: GeometricSession, query: str,
               domain: Optional[str]) -> Optional[ThreeColumnTrace]:
    """Solve one query and return its trace, or ``None`` if it could not be."""
    try:
        solution = session.ask(query, domain=domain)
    except QueryError as exc:
        # Malformed queries are reported, not raised.
        sys.stderr.write(f"malformed: {exc}\n")
        return None
    if not solution.ok:
        return None
    try:
        return build_trace(solution)
    except TCTError as exc:
        sys.stderr.write(f"trace error: {exc}\n")
        return None


def _print_solution_summary(out: Out, idx: int,
                            trace: Optional[ThreeColumnTrace],
                            code: Optional[int] = None) -> None:
    if trace is None:
        out.line(f"[{idx}] ok  routed" if code == 0
                 else f"[{idx}] UNSOLVED")
    else:
        out.line(f"[{idx}] ok  {trace.kind}")


def _batch_query(out: Out, session: GeometricSession, query: str,
                 domain: Optional[str], columns: Sequence[int],
                 fmt: str, verify: bool,
                 exactness_check: bool,
                 plan: bool = False, eng: bool = False
                 ) -> Tuple[int, Optional[ThreeColumnTrace]]:
    """Run one batch query; print to ``out``; return ``(exit_code, trace)``.

    With ``plan`` the question goes through the typed planner
    (:mod:`glm_universal.runtime.semantic_plan`) first; a planned answer that
    no three-column trace describes -- an exact computation of the planner's
    own -- is printed with the plan that licensed it instead of a trace.

    With ``eng`` the question goes through the engineering surface
    (:mod:`glm_universal.engineering.speak`) first, and through the planner
    when no engineering frame reads it; an engineering answer is printed with
    the frame that produced it and its working.
    """
    try:
        if eng:
            solution = session.ask_engineering(query)
        else:
            solution = (session.ask_planned(query) if plan
                        else session.ask(query, domain=domain))
    except QueryError as exc:
        out.line(f"QUERY   {query}")
        out.line(f"malformed: {exc}")
        return 1, None

    if eng and "engineering" in solution.payload:
        out.line(f"QUERY   {query}")
        if solution.ok:
            out.line(f"FRAME   {solution.payload['engineering']} "
                     f"({solution.payload.get('faculty', '')})")
            out.line(f"ANSWER  {solution.answer}")
            for step in solution.steps:
                out.line(f"  step  {step.language}")
            return 0, None
        out.line(f"REFUSED {solution.error or ''}")
        return 1, None

    if solution.payload.get("surface") == "cent":
        #  A refused question that asked for a computational method: the cent
        #  compiler's methods and ranked proposals (14 November 2026).  It has
        #  no three-column script of its own, so it prints as a reading.
        out.line(f"QUERY   {query}")
        out.line(f"COMPILER cent ({solution.payload.get('faculty', '')})")
        for line in solution.answer.splitlines():
            out.line(f"  {line}")
        return 0, None

    trace: Optional[ThreeColumnTrace] = None
    if solution.ok:
        try:
            trace = build_trace(solution)
        except TCTError as exc:
            if plan and solution.expected.get("plan_kind") == "query":
                # The planner read the question as one of the session's own
                # queries: the grammar's answer to that compiled query
                # carries the three-column trace the planner's does not.
                compiled = session.ask(solution.expected["plan"])
                if compiled.ok:
                    try:
                        trace = build_trace(compiled)
                    except TCTError:
                        trace = None
            if trace is not None:
                solution = compiled
            elif (plan or eng) and "plan" in solution.expected:
                out.line(f"QUERY   {query}")
                out.line(f"PLAN    {solution.expected['plan']}")
                out.line(f"ANSWER  {solution.answer}")
                return 0, None
            else:
                out.line(f"QUERY   {query}")
                out.line(f"trace error: {exc}")
                return 1, None
    else:
        out.line(f"QUERY   {query}")
        out.line(f"UNSOLVED        {solution.error or ''}")
        return 1, None

    if verify:
        trace = verify_trace(trace)

    if fmt == "json":
        out.write(_render_json(trace))
        out.line()
    elif fmt == "markdown":
        _render_markdown(out, trace, columns)
    else:
        _render_text(out, trace, columns)
        if solution.kind == "verify":
            semantics = solution.payload.get("verdict", {}).get(
                "semantics", "scalar")
            holds = solution.payload.get("verdict", {}).get("holds", True)
            if holds:
                out.line(f"holds under {semantics} semantics")
            else:
                out.line(f"fails under {semantics} semantics")

    if exactness_check:
        ok, offenders = script_is_exact(trace.script)
        if ok:
            out.line("script exact: construct no float, no RNG, stdlib only")
        else:
            out.line("script exact: FAILED")
            for o in offenders:
                out.line(f"  {o}")

    return 0, trace


# ===========================================================================
# 5.  INTERACTIVE MODE
# ===========================================================================

class _InteractiveState:
    """Mutable state for an interactive session."""

    def __init__(self, session: GeometricSession, out: Out,
                 columns: Sequence[int], verify: bool,
                 exactness_check: bool) -> None:
        self.session = session
        self.out = out
        self.columns = tuple(columns)
        self.verify = verify
        self.exactness_check = exactness_check
        self.last_trace: Optional[ThreeColumnTrace] = None
        self.exit_code = 0


def _print_banner(out: Out) -> None:
    out.rule("=")
    out.line("GLM -- Geometric Language Machine (interactive)")
    out.line("Type a query, or :help for meta-commands.  :quit to exit.")
    out.rule("=")


def _meta_help(out: Out) -> None:
    out.line("Meta-commands:")
    out.line("  :help              this list")
    out.line("  :domains           list loaded and available domains")
    out.line("  :kinds             list the readings a query can have")
    out.line("  :basis NAME        set the dimensional basis (EXT10 or SI7)")
    out.line("  :columns N[,N...]  which columns to show (1=lang,2=math,3=script)")
    out.line("  :verify on|off    run column 3 after each query")
    out.line("  :snapshot          print the session state as JSON")
    out.line("  :history           list queries asked so far")
    out.line("  :export PATH      write the last trace to PATH (.md/.json/.py)")
    out.line("  :quit              exit")


def _meta_domains(out: Out, session: GeometricSession) -> None:
    loaded = session.loaded_domains()
    out.line("domains:")
    for d in DOMAINS:
        mark = "*" if d in loaded else " "
        try:
            size = len(session.register(d)) if d in loaded else None
        except SolverError:
            size = None
        out.line(f"  {mark} {d:<14}  ({size if size is not None else 'lazy'})")


def _meta_kinds(out: Out) -> None:
    """List the declared query kinds, from the parser's one table.

    ``KINDS`` also holds ``"unknown"``, which is where a question with no
    declared reading lands, so it is listed apart rather than counted."""
    declared = [k for k in KINDS if k != "unknown"]
    out.line(f"query kinds ({len(declared)}):")
    width = max(len(k) for k in declared) + 2
    per_row = 4
    for start in range(0, len(declared), per_row):
        row = declared[start:start + per_row]
        out.line("  " + "".join(f"{k:<{width}}" for k in row).rstrip())
    out.line("  (a question with no declared reading is refused 'unrecognised "
             "query')")


def _meta_columns(state: _InteractiveState, args: str) -> None:
    args = args.strip()
    if not args:
        state.out.line(f"columns: {','.join(str(c) for c in state.columns)}")
        return
    try:
        cols = _parse_columns(args)
    except ValueError as exc:
        state.out.line(f"bad columns: {exc}")
        return
    state.columns = cols
    state.out.line(f"columns set to {','.join(str(c) for c in cols)}")


def _meta_basis(state: _InteractiveState, name: str) -> None:
    name = name.strip()
    if not name:
        state.out.line(f"basis: {state.session.basis}")
        return
    try:
        state.session.set_basis(name)
    except ValueError as exc:
        state.out.line(f"bad basis: {exc}")
        return
    state.out.line(f"basis set to {state.session.basis}")


def _meta_verify(state: _InteractiveState, args: str) -> None:
    arg = args.strip().lower()
    if arg in ("on", "true", "1", "yes"):
        state.verify = True
        state.out.line("verify on")
    elif arg in ("off", "false", "0", "no"):
        state.verify = False
        state.out.line("verify off")
    else:
        state.out.line(f"verify: {'on' if state.verify else 'off'}")


def _meta_snapshot(state: _InteractiveState) -> None:
    snap = state.session.snapshot()
    state.out.write(json.dumps(snap, indent=2, sort_keys=False))
    state.out.line()


def _meta_history(state: _InteractiveState) -> None:
    history = state.session.history
    if not history:
        state.out.line("no queries yet")
        return
    for r in history:
        flag = "ok" if r.ok else "FAIL"
        state.out.line(f"  [{r.index}] {flag:<4} {r.kind:<10} {r.raw_query}")


def _meta_export(state: _InteractiveState, target: str) -> None:
    target = target.strip()
    if not target:
        state.out.line("usage: :export PATH")
        return
    if state.last_trace is None:
        state.out.line("nothing to export yet")
        return
    _write_export(Path(target), state.last_trace, [state.last_trace])
    state.out.line(f"wrote {target}")


def _handle_meta(state: _InteractiveState, line: str) -> bool:
    """Handle one ``:command`` line.  Return True to continue, False to exit."""
    line = line[1:]  # strip the colon
    parts = line.split(None, 1)
    if not parts:
        state.out.line("unknown meta-command: (empty)")
        return True
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    if cmd in ("quit", "q", "exit"):
        return False
    if cmd in ("help", "h", "?"):
        _meta_help(state.out)
    elif cmd == "domains":
        _meta_domains(state.out, state.session)
    elif cmd == "kinds":
        _meta_kinds(state.out)
    elif cmd == "basis":
        _meta_basis(state, args)
    elif cmd == "columns":
        _meta_columns(state, args)
    elif cmd == "verify":
        _meta_verify(state, args)
    elif cmd == "snapshot":
        _meta_snapshot(state)
    elif cmd == "history":
        _meta_history(state)
    elif cmd == "export":
        _meta_export(state, args)
    else:
        state.out.line(f"unknown meta-command: :{cmd}")
    return True


def _interactive(out: Out, source: TextIO, session: GeometricSession,
                 columns: Sequence[int], verify: bool,
                 exactness_check: bool, banner: bool) -> int:
    from glm_universal.reasoning.timed_question import match_reply
    from glm_universal.runtime.conversation import (question_put,
                                                    reply_rewrite)
    state = _InteractiveState(session, out, columns, verify, exactness_check)
    if banner:
        _print_banner(out)
    idx = 0
    pending = None
    while True:
        line = source.readline()
        if line == "":
            # EOF
            break
        line = line.rstrip("\n")
        if not line.strip():
            continue
        if line.lstrip().startswith("#"):
            continue
        if line.startswith(":"):
            if not _handle_meta(state, line):
                break
            continue
        idx += 1
        line = settle_question(line)
        asked = line
        if pending is not None:
            # Phase 146: a reply to the question the previous answer ended
            # with is that query again, with the reply added
            token = match_reply(pending[1], line)
            if token is not None:
                asked = reply_rewrite(pending[0], pending[1], token)
                out.line(f"REPLY   {line!r} answers the previous question: "
                         f"{asked}")
        #  The question goes through the same router as ``-q`` (Phase 89),
        #  so the phrased toolbox, the reverse surface, the Python dialect
        #  and the analogy pilot answer in the REPL as they do in batch.
        #  The query is echoed once, by the answer path itself; echoing it
        #  here as well printed it twice.
        session.last_solution = None
        code, trace = _respelt_query(out, session, asked, state.columns,
                                     "text", state.verify,
                                     state.exactness_check)
        if code != 0:
            _print_refusal_hint(out, getattr(session, "last_solution", None))
        if trace is not None:
            state.last_trace = trace
        record = question_put(getattr(session, "last_solution", None))
        pending = (asked, record) if record else None
        if record:
            _print_question(out, record)
        _print_solution_summary(out, idx - 1, trace, code)
        if code != 0:
            state.exit_code = 1
    return state.exit_code


def _print_refusal_hint(out: Out, solution) -> None:
    """Say what a refusal means, and where the declared readings are listed.

    A question the parser reads with no declared kind is refused with the bare
    word ``unrecognised query``; the machine's own reading of that refusal (the
    sentence matched no classification rule) is in ``solution.answer``, and the
    list of readings it did not match is ``:kinds``.  Printed in the
    interactive surface only: the batch line is what the evaluation pins.
    """
    if solution is None or getattr(solution, "ok", True):
        return
    kind = getattr(solution, "kind", "")
    error = getattr(solution, "error", "") or ""
    if kind == "unknown":
        out.line(f"hint    the sentence matched no declared reading; "
                 f":kinds lists all {len(KINDS) - 1} of them")
    elif "names no carrier" in error:
        out.line("hint    no enabled register names it; :domains lists the "
                 "registers, and the carriers each one holds")


def _print_question(out: Out, record) -> None:
    """The question an answer ended with, its options numbered (Phase
    146): the next line typed may be the number or the text of one."""
    out.line(f"ASKS    {record['text']}")
    for k, o in enumerate(record["options"], 1):
        keeps = ", ".join(o["keeps"]) or "no member (a contradiction)"
        out.line(f"  {k}. {o['reply']}  -> {keeps}")


# ===========================================================================
# 6.  ARGUMENT PARSING
# ===========================================================================

def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser.

    Kept on a function so tests can inspect the help without invoking the
    program.
    """
    p = argparse.ArgumentParser(
        prog="GLM",
        description="Geometric Language Machine -- substrate-native reasoning CLI",
        add_help=True,
    )
    p.add_argument("-q", "--query", action="append", default=[],
                   metavar="QUERY",
                   help="one query to solve (repeatable for several)")
    p.add_argument("--query-file", metavar="PATH",
                   help="read queries from a file, one per line")
    p.add_argument("-c", "--columns", default="1,2", metavar="N[,N...]",
                   help="which columns to show: 1=language, 2=math, 3=script")
    p.add_argument("-f", "--format", default="text",
                   choices=("text", "json", "markdown"),
                   help="output format (default: text)")
    p.add_argument("-d", "--domain", default=None,
                   help="restrict concept resolution to one domain")
    p.add_argument("--export-trace", metavar="PATH", default=None,
                   help="write the trace to PATH (.md, .json, or .py)")
    p.add_argument("--verify-tct", action="store_true",
                   help="run column 3 in a fresh interpreter and verify")
    p.add_argument("--check-script-exactness", action="store_true",
                   help="AST-scan every generated script for floats/RNG/imports")
    p.add_argument("--list-domains", action="store_true",
                   help="list the available registers and exit")
    p.add_argument("--interactive", action="store_true",
                   help="enter the interactive REPL (read from --input)")
    p.add_argument("--plan", action="store_true",
                   help="read each -q question through the typed planner "
                        "(semantic_plan) and the grammar only, as before "
                        "Phase 89 -- since Phase 89 (K1) -q goes through "
                        "the multi-surface router by default")
    p.add_argument("--cross-check", action="store_true",
                   help="after a routed -q answer from a surface other than "
                        "the planner, ask the typed planner the same text "
                        "and report whether it answers (Phase 89)")
    p.add_argument("--grammar", action="store_true",
                   help="ask the grammar alone, without the typed planner")
    p.add_argument("--eng", action="store_true",
                   help="read each question through the engineering surface "
                        "(formula wheels, Smith chart, analogies, "
                        "delta-sigma), then the typed planner")
    p.add_argument("--python", action="append", default=[], metavar="SOURCE",
                   help="speak a Python program: evaluate it exactly on the "
                        "substrate and print its three columns, or a named "
                        "refusal (repeatable)")
    p.add_argument("--python-file", metavar="PATH", default=None,
                   help="speak the Python program held in PATH")
    p.add_argument("--reverse", action="append", default=[], metavar="TEXT",
                   help="reverse Three Column Thinking: the mathematics and "
                        "the script generate the language column -- 'say: "
                        "SOURCE', 'equivalent: A ; B', 'paraphrase: S', "
                        "'negate: S', 'solve for x: S', 'entails: P ; C', "
                        "'bounds of x: P' (repeatable)")
    p.add_argument("--steps", action="append", default=[], metavar="TEXT",
                   help="the stepwise planner: read TEXT as a chain of "
                        "planner steps -- a compound question ('is the "
                        "atomic number of iron prime'), a goal over the "
                        "formula wheels ('given voltage = 12 and resistance "
                        "= 4, what is the power') or a narrative ('given "
                        "..., find A, then B') -- with three columns per "
                        "step (repeatable; successive texts are one "
                        "conversation, so 'then ...' and 'why?' follow on)")
    p.add_argument("-a", "--ask", action="append", default=[], metavar="TEXT",
                   help="the connected path: give TEXT to the first surface "
                        "that reads it -- the toolbox ('tools', 'tool "
                        "<name>'), reverse TCT ('say:', 'entails:', ...), "
                        "the Python dialect, the engineering "
                        "surface, then the typed planner, which hands a "
                        "question it refuses to the stepwise planner -- and "
                        "name the surface (repeatable)")
    p.add_argument("--converse", action="append", default=[],
                   metavar="TEXT",
                   help="discourse state (Phase 92): successive texts are "
                        "one conversation over every surface -- 'describe "
                        "it', 'and oxygen?', 'the one before that', 'both "
                        "of them', 'them' and 'why?' bind to earlier turns, "
                        "a tie is carried as a column, and a follow-up that "
                        "cannot be bound is refused with its reason "
                        "(repeatable)")
    p.add_argument("--result", action="store_true",
                   help="print each -q, --ask, --converse, --steps, --python "
                        "or --reverse answer as the common result model "
                        "(runtime/evidence.py, Phase 169) in JSON: status, "
                        "evidence, witness, theorems, boundary, budget, open "
                        "tie, refusal reason, reply history, replayed; with "
                        "--verify-tct column 3 is replayed (Phase 171, "
                        "Phase 566)")
    p.add_argument("--no-banner", action="store_true",
                   help="suppress the interactive banner")
    p.add_argument("--input", metavar="PATH", default=None,
                   help="read interactive input from PATH instead of stdin")
    return p


def _load_query_file(path: Path) -> List[str]:
    """Read queries from a file, ignoring blanks and ``#`` comments."""
    text = path.read_text(encoding="utf-8")
    out: List[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        out.append(line)
    return out


# ===========================================================================
# 7.  DISPATCH
# ===========================================================================

#: Phase 156 (``studies/FRICTION_STUDY.md`` §2.5): a leading *tell me*, after
#: any courtesy opening the parser already strips, unless *about*, *whether* or
#: *if* follows it.
_TELL_ME = re.compile(
    r"^((?:(?:please|could you|can you|would you|kindly)\s+)*)tell me\s+"
    r"(?!(?:about|whether|if)\b)", re.IGNORECASE)
_RUN_OF_SPACE = re.compile(r"[ \t]+")


def settle_question(question: str) -> str:
    """The question with the small movements the survey found settled.

    Phase 156 slid every evaluation question a little (``FRICTION_STUDY.md``):
    doubled spaces stuck 21 of 222 questions, and a leading *can you tell me*
    stuck 159 and read the *me* of six as the dimension ``M``.  Here, in a
    question of one line holding no quotation mark or back-quote (a program or
    quoted text passes untouched, since its spacing can be its meaning), runs
    of spaces and tabs become one space, and a leading *tell me* is dropped as
    a courtesy unless *about*, *whether* or *if* follows it.  A question
    already written with single spaces and without that opening is returned
    unchanged.
    """
    if "\n" in question or any(q in question for q in "\"'`"):
        return question
    settled = _RUN_OF_SPACE.sub(" ", question).strip()
    return _TELL_ME.sub(lambda m: m.group(1), settled)


def main(argv: Optional[Sequence[str]] = None,
        out: Optional[TextIO] = None,
        source: Optional[TextIO] = None) -> int:
    """Run the CLI.

    Parameters
    ----------
    argv
        Argument vector, excluding ``argv[0]``.  Defaults to ``sys.argv[1:]``.
    out
        Where to write output.  Tests pass a :class:`io.StringIO`; the
        default is :data:`sys.stdout`.
    source
        Where to read interactive input from.  Tests pass a
        :class:`io.StringIO`; the default is :data:`sys.stdin`.

    Returns
    -------
    int
        Exit code: 0 on success, 1 if any query failed, 2 on usage error.
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    out_stream = Out(out)
    source_stream = source if source is not None else sys.stdin
    if source is None and args.input is not None:
        # '--input PATH' was declared but never read before Phase 146
        source_stream = open(args.input, encoding="utf-8")

    # ----- list-domains: short-circuit before anything else -----
    if args.list_domains:
        return _cmd_list_domains(out_stream)

    # ----- column validation: usage errors are exit 2 -----
    try:
        columns = _parse_columns(args.columns)
    except ValueError as exc:
        out_stream.line(f"usage error: {exc}")
        return 2

    # ----- Python speech: its own payload, its own exit code -----
    if args.python or args.python_file:
        sources = list(args.python)
        if args.python_file is not None:
            path = Path(args.python_file)
            if not path.exists():
                out_stream.line(f"usage error: python file not found: {path}")
                return 2
            sources.append(path.read_text(encoding="utf-8"))
        if args.result:
            return _print_cli_results(out_stream, "python_rows", sources,
                                      args.verify_tct)
        return _speak_python(out_stream, sources, columns, args.format,
                             args.verify_tct)

    # ----- reverse Three Column Thinking -----
    if args.reverse:
        if args.result:
            return _print_cli_results(out_stream, "reverse_rows", args.reverse,
                                      args.verify_tct)
        return _speak_reverse(out_stream, args.reverse, columns, args.format,
                              args.verify_tct)

    # ----- the stepwise planner -----
    if args.steps:
        if args.result:
            return _print_cli_results(out_stream, "steps_rows", args.steps,
                                      args.verify_tct)
        return _speak_steps(out_stream, args.steps, columns, args.format,
                            args.verify_tct)

    # ----- discourse state: one conversation over every surface -----
    if args.converse:
        if args.result:
            return _print_cli_results(out_stream, "converse_rows",
                                      args.converse, args.verify_tct)
        return _converse(out_stream, args.converse)

    # ----- the connected path: every surface, no flag -----
    if args.ask:
        if args.result:
            return _print_cli_results(out_stream, "ask_rows", args.ask,
                                      args.verify_tct)
        return _ask_connected(out_stream, args.ask, columns, args.format,
                              args.verify_tct, args.check_script_exactness)

    # ----- collect queries -----
    queries: List[str] = list(args.query)
    if args.query_file is not None:
        path = Path(args.query_file)
        if not path.exists():
            out_stream.line(f"usage error: query file not found: {path}")
            return 2
        queries.extend(_load_query_file(path))

    # ----- interactive mode -----
    if args.interactive:
        # In interactive mode, queries passed on the command line are
        # pre-run, then the REPL takes over.
        session = GeometricSession()
        if banner_suppressed(args):
            pass
        return _interactive(out_stream, source_stream, session, columns,
                            args.verify_tct, args.check_script_exactness,
                            banner=not args.no_banner)

    # ----- batch mode -----
    if not queries and not args.interactive:
        # No query and not interactive: print help, exit 2.
        parser.print_help(out_stream._stream)
        return 2

    session = GeometricSession()
    if args.result:
        return _print_results(out_stream, session, queries, args.verify_tct)
    traces: List[ThreeColumnTrace] = []
    worst = 0
    routed = _reads_through_router(args)
    for q in queries:
        q = settle_question(q)
        if routed:
            code, trace = _respelt_query(
                out_stream, session, q, columns, args.format,
                args.verify_tct, args.check_script_exactness,
                cross_check=args.cross_check)
        else:
            code, trace = _batch_query(
                out_stream, session, q, args.domain, columns, args.format,
                args.verify_tct, args.check_script_exactness,
                plan=_reads_through_planner(args), eng=args.eng)
        if trace is not None:
            traces.append(trace)
        worst = max(worst, code)

    if args.export_trace is not None:
        if not traces:
            out_stream.line("nothing to export: no solved queries")
            return worst
        target = Path(args.export_trace)
        # For .json exports of multiple traces, write the list.
        if target.suffix.lower() == ".json" and len(traces) > 1:
            target.write_text(
                json.dumps([t.as_dict(include_script=True) for t in traces],
                           indent=2, sort_keys=False),
                encoding="utf-8")
        else:
            _write_export(target, traces[-1], traces)

    return worst


def routed_result(session: GeometricSession, question: str,
                  replay: bool = False):
    """One question read as ``-q`` reads it, returned as the common result
    model (:class:`glm_universal.runtime.evidence.Result`).

    Phase 171 (``studies/EVIDENCE_IN_USE_STUDY.md``): the question is settled
    (:func:`settle_question`) and routed (``runtime.router.route``), as the
    Phase 169 census read it; on a refusal it is re-read once respelt
    (sintered), and the respelt reading is kept only if it answers, as
    :func:`_respelt_query` does.  The reading adds no answer and removes
    none."""
    from glm_universal.runtime import evidence as evm
    from glm_universal.runtime import router
    q = settle_question(question)
    routed = router.route(session, q)
    if not routed.answered:
        from glm_universal.runtime import respell, sinter
        if respell.enabled():
            again = sinter.respell_sintered(q)
            if again.changed:
                second = router.route(session, again.text)
                if second.answered:
                    return evm.from_routed(again.text, second, replay=replay)
    return evm.from_routed(q, routed, replay=replay)


def _print_cli_result_rows(out: "Out",
                           rows: Sequence[Dict[str, object]]) -> int:
    """``--ask/--converse/--steps/--python/--reverse --result``: print the
    rows as one JSON list.  Exit code 0 when every row is answered or open
    and no replay returned False; 1 otherwise (Phase 566)."""
    out.line(json.dumps(list(rows), indent=1, ensure_ascii=False))
    failed = any(row["status"] not in ("answered", "open")
                 or row["replayed"] is False for row in rows)
    return 1 if failed else 0


def _print_cli_results(out: "Out", reader: str, values: Sequence[str],
                       replay: bool) -> int:
    """Run one ``runtime.evidence_cli`` reader (named ``<mode>_rows``) and
    print its rows as one JSON list (Phase 566; one shared helper since the
    Phase 567 review)."""
    from glm_universal.runtime import evidence_cli
    return _print_cli_result_rows(
        out, getattr(evidence_cli, reader)(values, replay=replay))


def _print_results(out: "Out", session: GeometricSession,
                   queries: Sequence[str], replay: bool) -> int:
    """``-q ... --result``: every question as a :class:`Result`, one JSON
    list.  Exit code 0 when every question was answered (and, with
    ``--verify-tct``, every replay that ran verified); 1 otherwise."""
    rows = []
    worst = 0
    for q in queries:
        r = routed_result(session, q, replay=replay)
        if not r.answered or r.replayed is False:
            worst = 1
        rows.append(r.as_dict())
    out.line(json.dumps(rows, indent=1, ensure_ascii=False))
    return worst


def _speak_python(out: "Out", sources: Sequence[str], columns: Sequence[int],
                  fmt: str, verify: bool) -> int:
    """Evaluate each Python program and print its Three Column payload.

    Exit code 0 when every program was answered (and, under
    ``--verify-tct``, every column 3 printed ``VERIFIED True``); 1 when any
    was refused or failed verification.
    """
    from glm_universal.reasoning import python_speech as sp
    from glm_universal.runtime.planner_bridge import bridge_for, speak_text
    worst = 0
    payloads = []
    for src in sources:
        p, answered, body = speak_text(src, bridge_for(None))
        verdict = sp.verify_payload(p) if verify else None
        if not answered or (verdict is not None and not verdict["verified"]):
            worst = 1
        if fmt == "json":
            d = p.as_dict()
            if verdict is not None:
                d["verified"] = verdict["verified"]
            payloads.append(d)
            continue
        out.line("PYTHON: " + src.replace("\n", " ⏎ "))
        if not answered and p.answered:
            out.line("REFUSED " + body)
        if 1 in columns:
            out.line("COLUMN 1 — LANGUAGE")
            for line in p.column1:
                out.line("  " + line)
        if 2 in columns:
            out.line("COLUMN 2 — MATHEMATICS")
            for line in p.column2:
                out.line("  " + line)
        if 3 in columns:
            out.line("COLUMN 3 — RE-DERIVATION SCRIPT")
            for line in p.column3.splitlines():
                out.line("  " + line)
        if verdict is not None:
            what = "" if p.answered else " (the refusal's certificate)"
            out.line(f"VERIFIED {verdict['verified']}{what}")
        out.line("")
    if fmt == "json":
        out.line(json.dumps(payloads, indent=1, ensure_ascii=False))
    return worst


def _speak_reverse(out: "Out", texts: Sequence[str], columns: Sequence[int],
                   fmt: str, verify: bool) -> int:
    """Answer each reverse Three Column Thinking question (Phases 67-68).

    Column 1 is generated from column 2; under ``--verify-tct`` the column-3
    script re-reads it and re-checks the certificate in a fresh
    ``python3 -I``.  Exit code 0 when every question was answered (and
    verified); 1 otherwise.
    """
    from glm_universal.reasoning import reverse_tct_script as rs
    from glm_universal.runtime.python_tct import run_column3
    from glm_universal.runtime.reverse_relay import answer_any
    from glm_universal.runtime.tct_engine import package_root
    worst = 0
    payloads = []
    for text in texts:
        a = answer_any(text)
        script = rs.render_script(a, str(package_root())) if a.answered else ""
        verified = (run_column3(script)["verified"] if verify and a.answered
                    else None)
        if not a.answered or verified is False:
            worst = 1
        if fmt == "json":
            d = a.as_dict()
            if verified is not None:
                d["verified"] = verified
            payloads.append(d)
            continue
        out.line("REVERSE: " + text.replace("\n", " ⏎ "))
        out.line(("VERDICT " + a.verdict) if a.answered
                 else f"REFUSED {a.refusal}: {a.reason}")
        if 1 in columns:
            out.line("COLUMN 1 — LANGUAGE (generated from column 2)")
            for line in a.column1:
                out.line("  " + line)
        if 2 in columns:
            out.line("COLUMN 2 — MATHEMATICS")
            for line in a.column2:
                out.line("  " + line)
        if 3 in columns and script:
            out.line("COLUMN 3 — CHECKING SCRIPT")
            for line in script.splitlines():
                out.line("  " + line)
        if verified is not None:
            out.line(f"VERIFIED {verified}")
        out.line("")
    if fmt == "json":
        out.line(json.dumps(payloads, indent=1, ensure_ascii=False))
    return worst


def _print_chain(out: "Out", a, columns: Sequence[int],
                 verify: bool) -> Optional[bool]:
    """Print one stepwise verdict: every step with its columns, the answer,
    and under ``--verify-tct`` the chain's script run in a fresh
    interpreter."""
    from glm_universal.reasoning import stepwise_script as ss
    from glm_universal.runtime.python_tct import run_column3
    from glm_universal.runtime.tct_engine import package_root
    out.line("STEPWISE: " + a.text)
    if not a.answered:
        out.line(("REFUSED AMBIGUOUS: " if a.verdict == "ambiguous"
                  else f"REFUSED {a.refusal}: ") + a.reason)
        return None
    chain = a.chain
    out.line(f"ANSWER  {a.value}")
    for s in chain.steps:
        tag = "" if s.origin in ("asked", "given") else f"  [{s.origin}]"
        if 1 in columns:
            out.line(f"  {ss.sentence(s)}{tag}")
        if 2 in columns:
            out.line(f"      {ss.equation(s, chain.steps)}")
    if 1 in columns:
        out.line("  " + ss.answer_sentence(chain))
    for note in chain.notes:
        out.line("  note: " + note)
    ladder = getattr(a, "ladder", None)
    if ladder is not None:
        # Phase 151: the chain said as GLM-BAT and run by the batch machine
        from glm_universal.reasoning import planner_ladder as pl
        said = pl.describe(ladder)
        out.line("MACHINE " + said["program"])
        if 2 in columns:
            for line in said["program_lines"].splitlines():
                out.line("      " + line)
        out.line("  " + said["drift"])
        out.line("  " + said["pipeline"])
    script = ss.render_script(chain, str(package_root()))
    if 3 in columns:
        out.line("COLUMN 3 — CHECKING SCRIPT")
        for line in script.splitlines():
            out.line("  " + line)
    if verify:
        got = run_column3(script)
        for line in got["stdout"].splitlines():
            if line.startswith("STEP") or line.startswith("ALIGNED"):
                out.line("  " + line)
        ok = bool(got["verified"])
        if ladder is not None:
            from glm_universal.reasoning import batch_speech as bs
            for name, (bat, _claim) in pl.column3_scripts(
                    chain, ladder).items():
                passed, last = bs.run_script(bat)
                out.line(f"  MACHINE {name}: {last}")
                ok = ok and passed
        out.line(f"VERIFIED {ok}")
        return ok
    return None


def _speak_steps(out: "Out", texts: Sequence[str], columns: Sequence[int],
                 fmt: str, verify: bool) -> int:
    """The stepwise planner (Phase 72) on each text, as one conversation.

    Exit code 0 when every text was answered (and verified); 1 otherwise.
    """
    from glm_universal.runtime.stepwise import StepwiseConversation
    conv = StepwiseConversation(GeometricSession())
    worst = 0
    payloads = []
    for text in texts:
        a = conv.ask(text)
        if fmt == "json":
            payloads.append(a.as_dict())
            worst = max(worst, 0 if a.answered else 1)
            continue
        verified = _print_chain(out, a, columns, verify)
        if not a.answered or verified is False:
            worst = 1
        out.line("")
    if fmt == "json":
        out.line(json.dumps(payloads, indent=1, ensure_ascii=False))
    return worst


def conversation_window() -> int:
    """The number of unrelated turns a question survives (Phase 173)."""
    from glm_universal.runtime import conversation as cv
    return cv.OPEN_TIE_WINDOW


def _converse(out: "Out", texts: Sequence[str]) -> int:
    """Answer successive texts as one conversation (Phase 92).

    :class:`glm_universal.runtime.discourse.Discourse` with the router as its
    licence: a text the machine answers as written is answered as written;
    a follow-up is bound to an earlier turn, or refused with its reason.
    """
    from glm_universal.runtime.conversation import FollowUpError
    from glm_universal.runtime.discourse import Discourse
    conversation = Discourse(GeometricSession(), surfaces=True)
    worst = 0
    for text in texts:
        out.line(f"TURN    {len(conversation.turns)}")
        out.line(f"QUERY   {text}")
        if conversation.shape_of(text) is None:
            late = conversation.expired_fit(text)
            if late:
                # Phase 173: a reply to a question the window closed is said
                # to be late, then read as the whole query it now is
                out.line(f"NOTE    {text!r} would have answered the question "
                         f"of turn {late[0]}, closed after "
                         f"{conversation_window()} unrelated turns; it is "
                         f"read as a whole query")
        try:
            solution = conversation.ask(text)
        except FollowUpError as error:
            out.line(f"REFUSED {error.reason}: {error}")
            worst = 1
            continue
        turn = conversation.turns[-1]
        if turn.binding is not None:
            out.line(f"BOUND   {turn.binding.sentence}")
        if solution.kind == "column":
            out.line(f"COLUMN  {solution.payload['binding']}")
            for cell in solution.payload["cells"]:
                out.line(f"  {cell['row']}: {cell['answer']}")
            continue
        out.line(("ANSWER  " if solution.ok else "REFUSED ")
                 + str(solution.answer))
        if turn.question:
            _print_question(out, turn.question)
        if not solution.ok:
            worst = 1
    return worst


def _ask_connected(out: "Out", texts: Sequence[str], columns: Sequence[int],
                   fmt: str, verify: bool, exactness_check: bool) -> int:
    """Give each text to the first surface that reads it (Phase 66).

    :func:`glm_universal.runtime.router.reader_of` names the surface; each
    surface's own renderer prints the verdict, so an answer looks the same
    whether it was reached by its flag or by this path.
    """
    from glm_universal.runtime import router, toolbox
    session: Optional[GeometricSession] = None
    worst = 0
    for text in texts:
        surface = router.handed_surface(text, router.reader_of(text))
        out.line(f"SURFACE {surface}")
        if surface == "toolbox":
            got = toolbox.run_tool(text)
            out.line(f"QUERY   {text}")
            out.line(("ANSWER  " if got.ok else "REFUSED ") + got.text)
            code = 0 if got.ok else 1
        elif surface == "reverse":
            code = _speak_reverse(out, [text], columns, fmt, verify)
        elif surface == "python":
            code = _speak_python(out, [text], columns, fmt, verify)
        elif surface == "frames":
            code = _speak_frames(out, text, columns, fmt)
        else:
            if session is None:
                session = GeometricSession()
            if surface == "planner":
                from glm_universal.reasoning import nl_composition as nl
                meaning = nl.ask(session, text)
                if meaning is not None:
                    code = _print_meaning(out, text, meaning, fmt,
                                          show_surface=False)
                    worst = max(worst, code)
                    continue
            stepped = None
            phrased = None
            if surface == "planner":
                stepped = router._stepwise(session, text) \
                    if not _planner_answers(session, text) else None
                if stepped is not None and not stepped.answered or \
                        stepped is None and not _planner_answers(session,
                                                                 text):
                    phrased = router._phrased_tool(text)
            if phrased is not None:
                code = _print_phrased(out, text, phrased, fmt)
            elif stepped is not None and fmt != "json":
                verified = _print_chain(out, stepped.payload, columns, verify)
                code = 0 if stepped.answered and verified is not False else 1
            elif stepped is not None:
                out.line(json.dumps(stepped.payload.as_dict(), indent=1,
                                    ensure_ascii=False))
                code = 0 if stepped.answered else 1
            else:
                code, _ = _batch_query(out, session, text, None, columns,
                                       fmt, verify, exactness_check,
                                       plan=True,
                                       eng=surface == "engineering")
        worst = max(worst, code)
    return worst


def _speak_frames(out: "Out", text: str, columns: Sequence[int],
                  fmt: str) -> int:
    """Print a question frame's reading (Phase 89): the verdict, the frame,
    the three columns, and the column-3 gate's line -- the gate already ran
    the script under ``python3 -I`` before anything here is printed."""
    from glm_universal.runtime import question_frames as qf
    rd = qf.read(text)
    if fmt == "json":
        out.line(json.dumps(rd.as_dict(), indent=1, ensure_ascii=False))
        return 0 if rd.answered else 1
    out.line(f"QUERY   {text}")
    out.line(f"FRAME   {rd.frame} (computed by {rd.backing})")
    out.line(("ANSWER  " + rd.value) if rd.answered
             else f"REFUSED {rd.code}: {rd.value}")
    if 1 in columns:
        out.line("COLUMN 1 — LANGUAGE")
        out.line("  " + rd.column1)
    if 2 in columns:
        out.line("COLUMN 2 — MATHEMATICS")
        out.line("  " + rd.column2)
    if 3 in columns:
        out.line("COLUMN 3 — RE-DERIVATION SCRIPT")
        for line in rd.script.splitlines():
            out.line("  " + line)
    if rd.gate is not None:
        out.line(f"VERIFIED {rd.gate[0]} (python3 -I: {rd.gate[1]})")
    for d in rd.disputes:
        out.line(f"DISPUTED {d}")
    out.line("")
    return 0 if rd.answered else 1


def _respelt_query(out: "Out", session: GeometricSession, text: str,
                   columns: Sequence[int], fmt: str, verify: bool,
                   exactness_check: bool, cross_check: bool = False
                   ) -> Tuple[int, Optional[ThreeColumnTrace]]:
    """Phase 157 (``studies/FRICTION_TWO_STUDY.md`` §2.1): the routed reading,
    and on a refusal one re-read of the question respelt by spelling and by
    use (:mod:`glm_universal.runtime.respell`).  The respelt reading is
    printed, after a ``RESPELT`` line, only if it answers; otherwise the
    original refusal is printed unchanged.  A question that answers is never
    re-read (``FrictionTwo.lean``, ``reread_keeps_answer``).

    Phase 159 (``studies/THERMO_FRICTION_STUDY.md`` §2.3): the respelling is
    the sintered one (:mod:`glm_universal.runtime.sinter`) -- the register
    lexicon's words are known, and a token the corpus vocabulary cannot read
    back is read against that lexicon once (``sinter_keeps_solid``)."""
    from glm_universal.runtime import respell, sinter
    first = io.StringIO()
    code, trace = _routed_query(Out(first), session, text, columns, fmt,
                                verify, exactness_check, cross_check)
    if code != 0 and respell.enabled():
        again = sinter.respell_sintered(text)
        if again.changed:
            second = io.StringIO()
            code2, trace2 = _routed_query(Out(second), session, again.text,
                                          columns, fmt, verify,
                                          exactness_check, cross_check)
            if code2 == 0:
                out.line(f"RESPELT  {again.note()}")
                out.write(second.getvalue())
                return code2, trace2
    out.write(first.getvalue())
    return code, trace


def _print_meaning(out: "Out", text: str, solution, fmt: str,
                   show_surface: bool = True) -> int:
    """Print a meaning-harvest answer or named refusal for one question."""
    if fmt == "json":
        out.line(json.dumps({"surface": "planner", "definition": True,
                             "query": text, "answered": bool(solution.ok),
                             "answer": solution.answer}, indent=1,
                            ensure_ascii=False))
    else:
        if show_surface:
            out.line("SURFACE planner (definition harvest)")
        out.line(f"QUERY   {text}")
        out.line(("ANSWER  " if solution.ok else "REFUSED ")
                 + str(solution.answer))
    return 0 if solution.ok else 1


def _routed_query(out: "Out", session: GeometricSession, text: str,
                  columns: Sequence[int], fmt: str, verify: bool,
                  exactness_check: bool, cross_check: bool = False
                  ) -> Tuple[int, Optional[ThreeColumnTrace]]:
    """K1 (Phase 89, the owner's Option A): ``-q`` goes through the
    multi-surface router.  A question the planner reads is answered exactly
    as before (its trace kept for ``--export-trace``), with the stepwise
    planner consulted only on a refusal; any other surface prints as
    ``--ask`` prints it.  ``cross_check`` asks the typed planner the same
    text afterwards and prints whether it agrees -- the set-aside planner as
    a validation check (``studies/QUESTION_SET_B_STUDY.md`` §5)."""
    from glm_universal.runtime import router
    surface = router.reader_of(text)
    if surface != "planner":
        code = _ask_connected(out, [text], columns, fmt, verify,
                              exactness_check)
        if cross_check:
            out.line("CROSS-CHECK typed planner: " +
                     ("answers" if _planner_answers(session, text)
                      else "refuses (no check available)"))
        return code, None
    from glm_universal.reasoning import nl_composition as nl
    meaning = nl.ask(session, text)
    if meaning is not None:
        return _print_meaning(out, text, meaning, fmt), None
    if not _planner_answers(session, text):
        stepped = router._stepwise(session, text)
        if stepped is None or not stepped.answered:
            phrased = router._phrased_tool(text)
            if phrased is not None:
                return _print_phrased(out, text, phrased, fmt), None
        if stepped is not None:
            out.line("SURFACE planner (stepwise)")
            if fmt != "json":
                verified = _print_chain(out, stepped.payload, columns, verify)
                return (0 if stepped.answered and verified is not False
                        else 1), None
            out.line(json.dumps(stepped.payload.as_dict(), indent=1,
                                ensure_ascii=False))
            return (0 if stepped.answered else 1), None
    return _batch_query(out, session, text, None, columns, fmt, verify,
                        exactness_check, plan=True)


def _print_phrased(out: "Out", text: str, routed, fmt: str) -> int:
    """Print a verdict a tool gave for an English opening (Phase 136): the
    planner, the grammar and the stepwise planner refused, and
    :data:`glm_universal.runtime.toolbox.TOOL_PHRASES` read the text as a
    tool request that answers."""
    if fmt == "json":
        out.line(json.dumps({"surface": "toolbox", "phrased": True,
                             "query": text, "answer": routed.text},
                            indent=1, ensure_ascii=False))
        return 0
    out.line("SURFACE toolbox (phrased, after the planner refused)")
    out.line(f"QUERY   {text}")
    out.line("ANSWER  " + routed.text)
    return 0


def _planner_answers(session: GeometricSession, text: str) -> bool:
    """Whether the typed planner (and the grammar behind it) answers."""
    from glm_universal.runtime.parser import QueryError
    try:
        return bool(session.ask_planned(text).ok)
    except QueryError:
        return False


def _reads_through_planner(args: argparse.Namespace) -> bool:
    """Whether a batch question is read by the typed planner first.

    The planner is the default since Phase 63 (item R1 of
    ``studies/SUBSTRATE_NATIVE_COGNITION_STUDY.md``): on the contract cases
    it changes no outcome, and it reaches the certificate, recognition,
    dimensional and interval frames.  ``--grammar`` asks the grammar alone,
    and so does ``--domain``, which only the grammar honours.  ``--plan`` is
    kept, and now only states the default.
    """
    if args.plan:
        return True
    return not args.grammar and args.domain is None


def _reads_through_router(args: argparse.Namespace) -> bool:
    """Whether a batch ``-q`` question goes through the multi-surface router
    (K1, Phase 89: the default).  ``--plan`` keeps the pre-Phase-89 typed
    planner path, ``--grammar`` and ``--domain`` the grammar alone, and
    ``--eng`` the engineering-first path."""
    return not (args.plan or args.grammar or args.eng
                or args.domain is not None)


def banner_suppressed(args: argparse.Namespace) -> bool:
    return bool(args.no_banner)


def _cmd_list_domains(out: Out) -> int:
    """Print every domain with its register size."""
    out.line("domains:")
    out.line(f"  {'name':<14}  {'count':>6}    basis")
    out.line(f"  {'----':<14}  {'-----':>6}    -----")
    sess = GeometricSession()
    for d in DOMAINS:
        try:
            size = len(sess.register(d))
        except SolverError:
            size = 0
        out.line(f"  {d:<14}  {size:>6}    EXT10/SI7")
    return 0


# ===========================================================================
# 8.  ENTRY POINT
# ===========================================================================

def _entry() -> None:
    sys.exit(main())


if __name__ == "__main__":
    _entry()
