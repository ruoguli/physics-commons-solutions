#!/usr/bin/env bash
set -euo pipefail
here="$(cd -- "$(dirname -- "$0")" && pwd)"
out="$here/check_output.txt"
: > "$out"
{
  echo '$ python3 -B verify_spin1.py'
  python3 -B "$here/verify_spin1.py"
  echo
  echo '$ python3 -B verify_fullrank_seed.py'
  python3 -B "$here/verify_fullrank_seed.py"
} >> "$out" 2>&1
echo >> "$out"
echo 'Prior checker replay output (accepted symmetric-power result #6585)' >> "$out"
cat "$here/prior_symm/replay.txt" >> "$out"
echo >> "$out"
echo 'Prior checker replay output (accepted Grassmannian result #11034)' >> "$out"
cat "$here/prior_grassmann/replay.txt" >> "$out"
