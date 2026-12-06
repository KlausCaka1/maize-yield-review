"""Verify frozen input bytes and supplied output file manifest."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

inputs = json.loads((ROOT / "data/input_hashes.json").read_text())
for name, expected in inputs.items():
    actual = sha256(ROOT / "data" / name)
    if actual != expected:
        raise ValueError(f"Input checksum mismatch: {name}")
with (ROOT / "results/audit/output_manifest.csv").open(newline="") as handle:
    records = list(csv.DictReader(handle))
for row in records:
    path = ROOT / "results" / row["relative_path"]
    if path.stat().st_size != int(row["bytes"]) or sha256(path) != row["sha256"]:
        raise ValueError(f"Output checksum mismatch: {path}")
print(f"Verified {len(inputs)} input snapshots and {len(records)} archived output files.")
