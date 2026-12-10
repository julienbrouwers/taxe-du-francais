"""Where results are written.

- results/      the reference measurements published with this repository (9 December 2026);
- my_results/   your own measurements (default, git-ignored), compared with the reference by compare.py.
Set RESULTS_DIR=results only to update the reference itself.
"""
import os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "results"
RES = ROOT / os.environ.get("RESULTS_DIR", "my_results")
RES.mkdir(exist_ok=True)
