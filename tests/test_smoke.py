#!/usr/bin/env python3
"""Smoke test: unlabeled claims flagged, labeled pass."""
import pathlib, subprocess, sys, tempfile
script = pathlib.Path(__file__).parent.parent / "scripts" / "label_check.py"
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d)/"claims.txt"
    f.write_text("We beat everyone, 99% accuracy.\nTeam fit, sample of 131, not independently validated: median 1.85.\n")
    r = subprocess.run([sys.executable, str(script), str(f)], capture_output=True, text=True)
    assert r.returncode == 1 and "1 unlabeled" in r.stdout
print("PASS honest-validation-labeling")
