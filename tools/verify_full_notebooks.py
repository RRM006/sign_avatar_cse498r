"""Validate every generated notebook and compile its ordinary Python cells. Execute no cell."""
from pathlib import Path
import json
import nbformat

root = Path(__file__).resolve().parents[1]
paths = sorted((root / "versions/full_v1/notebooks").glob("*.ipynb"))
assert len(paths) == 10, "Expected all ten operational notebooks"
for path in paths:
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for cell in notebook.cells:
        if cell.cell_type == "code":
            assert not cell.outputs and cell.execution_count is None
            compile(cell.source, str(path), "exec")
print(json.dumps({"status": "PASS", "notebooks": len(paths), "cells_executed": 0}))
