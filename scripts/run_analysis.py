"""Execute the tracked notebook in order using a headless CPU backend."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("MAIZE_DATA_DIR", str(ROOT / "data"))
os.environ.setdefault("MAIZE_WORKDIR", str(ROOT / "reproduced"))
notebook = json.loads((ROOT / "analysis.ipynb").read_text(encoding="utf-8"))
namespace = {"__name__": "__main__"}
for i, cell in enumerate(notebook["cells"]):
    if cell["cell_type"] == "code":
        print(f"Running cell {i}", flush=True)
        exec(compile("".join(cell["source"]), f"analysis.ipynb:cell-{i}", "exec"), namespace)
