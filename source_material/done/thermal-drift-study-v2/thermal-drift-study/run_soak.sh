#!/usr/bin/env bash
# run_soak.sh -- the long heavy TMR soak (exp4). Default 2700 s (45 min);
# pass a duration in seconds to override, e.g. ./run_soak.sh 28800 for overnight.
set -euo pipefail
cd "$(dirname "$0")"
python3 exp4_soak.py "${1:-2700}"
