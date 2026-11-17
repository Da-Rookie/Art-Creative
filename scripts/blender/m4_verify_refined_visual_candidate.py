"""Run the existing refined-candidate verifier against the new visual candidate."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
source = (ROOT / 'scripts/blender/m4_verify_refined_candidate.py').read_text()
source = source.replace(
    "CANDIDATE = BASE / 'deddrop-M4-high-fidelity-review.blend'",
    "CANDIDATE = BASE / 'deddrop-M4-high-fidelity-review-refined-20261117.blend'",
).replace(
    "BASE / 'review/refined-candidate-verification.json'",
    "BASE / 'review/refined-visual-candidate-verification.json'",
)
exec(compile(source, str(ROOT / 'scripts/blender/m4_verify_refined_candidate.py'), 'exec'), globals(), globals())
