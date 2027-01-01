#!/usr/bin/env python3
"""Replay the two issue-posted 48Ca spectra in a disposable RAM-backed directory."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if len(sys.argv) != 2:
    raise SystemExit("usage: replay.sh /path/to/bigstick.x")
bigstick = Path(sys.argv[1]).resolve()
if not bigstick.is_file():
    raise SystemExit(f"BIGSTICK executable not found: {bigstick}")
here = Path(__file__).resolve().parent
inputs = {
    "ca48_low_spec": "n\nca48_low_spec\nfp0\n0 8\n0\nca48_low\n1. 42. 48. 0.3\nend\nld\n50 600\n",
    "ca48_high_spec": "n\nca48_high_spec\nfp0\n0 8\n0\nca48_high\n1. 42. 48. 0.3\nend\nld\n50 600\n",
}
with tempfile.TemporaryDirectory(prefix="pc91152-replay-", dir="/dev/shm") as scratch:
    work = Path(scratch)
    for name in ("ca48_low.int", "ca48_high.int", "fp0.sps"):
        shutil.copy2(here / name, work / name)
    for stem, answers in inputs.items():
        result = subprocess.run([str(bigstick)], cwd=work, input=answers,
                                text=True, capture_output=True, check=True)
        (here / f"{stem}.out").write_text(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr, end="")
print("Saved both BIGSTICK stdout spectra; run check_spectra.py next.")
