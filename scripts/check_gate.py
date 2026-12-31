#!/usr/bin/env python3
"""Check records; never infer or grant human approval."""
import csv
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
state = json.loads((ROOT / "docs/approval.json").read_text())
cad = state["cad"]
sources = list((ROOT / "cad").rglob("*.scad"))
with (ROOT / "cad/exports.tsv").open(newline="") as manifest:
    reader = csv.DictReader(manifest, delimiter="\t")
    if reader.fieldnames != ["kind", "source", "output"]:
        sys.exit("Malformed cad/exports.tsv header.")
    rows = list(reader)
if sources or rows:
    if cad.get("status") != "approved" or not all(isinstance(cad.get(k), str) and cad[k].strip() for k in ("revision", "evidence")):
        sys.exit("CAD exists but explicit revision-specific approval is not recorded.")
    concept = state["concept"]
    if concept.get("status") != "approved" or not concept.get("evidence"):
        sys.exit("CAD requires a recorded approved concept.")
    if not rows:
        sys.exit("CAD exists but exports.tsv specifies no entry points.")
    names = set()
    for row in rows:
        source = PurePosixPath(row["source"])
        output = row["output"]
        if (row["kind"] not in {"part", "assembly"} or source.is_absolute()
                or ".." in source.parts or not source.parts or source.parts[0] != "cad"
                or source.suffix != ".scad" or not (ROOT / source).is_file()
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", output)
                or output in names):
            sys.exit(f"Invalid or duplicate export entry: {row}")
        names.add(output)
print(f"Approval record and export manifest OK ({len(sources)} CAD sources, {len(rows)} entries).")
