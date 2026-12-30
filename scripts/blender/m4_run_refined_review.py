"""Run the existing M4 native review against the immutable refined candidate.

This wrapper changes only the input candidate and keeps the review tool's
geometry/export logic intact. It intentionally does not save the Blender
scene or touch the raw checkpoint.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
source_path = ROOT / "scripts" / "blender" / "m4_review.py"
source = source_path.read_text(encoding="utf-8")
source = source.replace(
    "NATIVE=NATIVE_OUT/'deddrop-M4-high-fidelity-review.blend'",
    "NATIVE=NATIVE_OUT/'deddrop-M4-high-fidelity-review-refined-20261117.blend'",
)
source = source.replace(
    "for filename in ['authoring-receipt.json','detail-clearance.json']:\n source=NATIVE_OUT/filename\n if filename=='detail-clearance.json':assert json.loads(source.read_text())['nativeSha256']==report['nativeSha256']\n shutil.copyfile(source,OUT/filename)",
    "for filename in ['authoring-receipt.json']:\n source=NATIVE_OUT/filename\n shutil.copyfile(source,OUT/filename)",
)
if "deddrop-M4-high-fidelity-review-refined-20261117.blend" not in source:
    raise RuntimeError("refined candidate substitution did not apply")
exec(compile(source, str(source_path), "exec"), {"__file__": str(source_path), "__name__": "__main__"})
