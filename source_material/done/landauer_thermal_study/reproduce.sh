#!/usr/bin/env bash
# Reproduce the whole Landauer thermal study from a clean clone of the GLM.
#
#   ./reproduce.sh [--glm /path/to/existing/GLM] [--out /path/to/output]
#
# With no arguments it clones the GLM at the pinned commit into ./work/GLM,
# installs the study into it, re-runs every report, re-generates every figure,
# re-runs the test suite and diffs the fresh data against data/ in this package.
#
# Nothing here runs a command the GLM repository holds (AGENTS.md §0): no
# corpus --check/--refresh/--write/--remeasure, no cache census, no pinned
# take, no sign-off gate.  The one command that rewrites a generated file is
# `figures --write`, which touches FIGURES.md only and is not held.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GLM_DIR=""
OUT_DIR="$HERE/reproduced"
PYLIBS="$HERE/work/pylibs"
REPO_URL="https://github.com/DigitalEuan/GLM"
COMMIT="$(cat "$HERE/GLM_COMMIT.txt")"

while [ $# -gt 0 ]; do
  case "$1" in
    --glm) GLM_DIR="$2"; shift 2 ;;
    --out) OUT_DIR="$2"; shift 2 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

say() { printf '\n\033[1m== %s\033[0m\n' "$*"; }

say "0. prerequisites"
command -v python3 >/dev/null || { echo "python3 is required" >&2; exit 1; }
echo "python3: $(python3 --version)"
mkdir -p "$HERE/work" "$OUT_DIR"/{data,figures,paper}

if ! python3 -c "import yaml" 2>/dev/null || ! python3 -c "import pytest" 2>/dev/null \
   || ! python3 -c "import matplotlib" 2>/dev/null || ! python3 -c "import reportlab" 2>/dev/null; then
  say "1. installing python dependencies into $PYLIBS"
  python3 -m pip install --quiet --target "$PYLIBS" pyyaml pytest matplotlib reportlab pypdf
else
  say "1. python dependencies already present"
fi
export PYTHONPATH="$PYLIBS${PYTHONPATH:+:$PYTHONPATH}"

say "2. the GLM repository"
if [ -z "$GLM_DIR" ]; then
  GLM_DIR="$HERE/work/GLM"
  if [ ! -d "$GLM_DIR/.git" ]; then
    git clone "$REPO_URL" "$GLM_DIR"
  fi
  git -C "$GLM_DIR" fetch --quiet origin "$COMMIT" || true
  git -C "$GLM_DIR" checkout --quiet "$COMMIT"
else
  echo "using the existing clone at $GLM_DIR"
  echo "HEAD: $(git -C "$GLM_DIR" rev-parse HEAD)"
  echo "pinned in this package: $COMMIT"
fi
cd "$GLM_DIR"

say "3. installing the study into the GLM tree"
install -m 644 "$HERE/code/landauer_thermal.py"        src/glm_universal/reasoning/
install -m 644 "$HERE/code/test_landauer_thermal.py"   src/glm_universal/tests/
install -m 644 "$HERE/code/LANDAUER_THERMAL_STUDY.md"  studies/
install -m 644 "$HERE/code/LANDAUER_THERMAL_STUDY.yaml" studies/
if git apply --check "$HERE/patch/toolbox_and_figures.patch" 2>/dev/null; then
  git apply "$HERE/patch/toolbox_and_figures.patch"
  echo "applied the toolbox/figures patch"
else
  echo "the patch does not apply cleanly here (already applied, or the tree moved);"
  echo "the instrument itself is installed and importable regardless -- only"
  echo "'tool landauer' needs the patch."
fi

say "4. the instrument, through the GLM's own command line"
PYTHONPATH="$PYLIBS:src" python3 src/GLM.py -a "tool landauer" --no-banner
PYTHONPATH="$PYLIBS:src" python3 src/GLM.py -a "tool landauer optimal" --no-banner

say "5. the test suite"
PYTHONPATH="$PYLIBS:src" python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py -q -p no:cacheprovider

say "6. re-generating the data"
PYTHONPATH="$PYLIBS:src" python3 - "$OUT_DIR/data" <<'PYEOF'
import json, pathlib, sys
from fractions import Fraction
from glm_universal.reasoning import landauer_thermal as lt

def enc(o):
    if isinstance(o, Fraction):
        return {"fraction": str(o), "decimal": float(o)}
    if isinstance(o, tuple): return [enc(x) for x in o]
    if isinstance(o, dict): return {str(k): enc(v) for k, v in o.items()}
    if isinstance(o, list): return [enc(x) for x in o]
    return o

out = pathlib.Path(sys.argv[1])
reports = {
 "landauer_thermal_report": lt.landauer_thermal_report(),
 "optimality_report": lt.optimality_report(),
 "access_report": lt.access_report(),
 "noise_report": lt.noise_report(),
 "maintenance_rate": lt.maintenance_rate_report(),
 "initialisation": lt.initialisation_report(),
 "dirty_ancilla": lt.dirty_ancilla_report(),
 "sampling": lt.sampling_report(),
 "noise_native": lt.noise_native_report(),
 "marks_N1_N4": lt.marks_noise(),
 "operation_ledger": lt.operation_ledger(),
 "access_ledger": lt.access_ledger(),
 "exchange_rate": lt.exchange_rate(),
 "same_work": lt.same_work_report(),
 "reclaim": lt.reclaim_report(),
 "normalisation": lt.normalisation_report(),
 "counter": lt.counter_report(8),
 "break_even": lt.break_even_report(),
 "decoder_cost": lt.decoder_cost_report(),
 "target_reach": lt.target_reach_report(0x000007, 0x000003),
 "marks_L1_L6": lt.marks(),
 "marks_A1_A4": lt.marks_access(),
 "procedure_table": lt.procedure_table(),
}
for name, value in reports.items():
    (out / f"{name}.json").write_text(json.dumps(enc(value), indent=1, sort_keys=True))
print("wrote", len(reports), "data files to", out)
PYEOF

say "7. re-generating the figures"
PYTHONPATH="$PYLIBS:src" python3 "$HERE/code/make_figures.py" --out "$OUT_DIR/figures"

say "8. re-rendering the paper"
( cd "$HERE" && PYTHONPATH="$PYLIBS" python3 code/make_pdf.py \
    --paper paper/PAPER.md --out "$OUT_DIR/paper/PAPER.pdf" --figures "$OUT_DIR/figures" )

say "9. comparing against the archived data in this package"
if diff -r "$HERE/data" "$OUT_DIR/data" > "$OUT_DIR/data_diff.txt" 2>&1; then
  echo "IDENTICAL: every recomputed figure matches data/ byte for byte."
else
  echo "DIFFERENCES FOUND -- see $OUT_DIR/data_diff.txt"
  echo "(a difference means the GLM's constants or code moved since this package was made)"
fi

say "done"
echo "reproduced into: $OUT_DIR"
echo "  data/     $(ls "$OUT_DIR/data" | wc -l) files"
echo "  figures/  $(ls "$OUT_DIR/figures" | wc -l) files"
echo "  paper/    $(ls "$OUT_DIR/paper" | wc -l) file"
