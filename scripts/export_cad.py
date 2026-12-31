#!/usr/bin/env python3
"""Compile registered CAD entries. Run from a checkout after approval."""
import csv
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, str(ROOT / "scripts/check_gate.py")], check=True)
with (ROOT / "cad/exports.tsv").open(newline="") as manifest:
    rows = list(csv.DictReader(manifest, delimiter="\t"))
if not rows:
    print("No CAD authorized or registered; nothing to export.")
    sys.exit(0)
for row in rows:
    source = ROOT / row["source"]
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    base = ["openscad", "--hardwarnings"]
    outputs = []
    if row["kind"] == "part":
        outputs.append((out / f'{row["output"]}.stl', []))
    outputs.append((out / f'{row["output"]}.png',
                    ["--render", "--autocenter", "--viewall", "--imgsize=1000,800"]))
    for destination, options in outputs:
        destination.unlink(missing_ok=True)
        subprocess.run(base + options + ["-o", str(destination), str(source)],
                       cwd=ROOT, check=True, timeout=300)
        if not destination.is_file() or destination.stat().st_size == 0:
            sys.exit(f"Missing or empty export: {destination}")
