"""Run existing scoped native audits against the refined candidate path."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for name, replacements in {
    'm4_detail_clearance.py': [
        ("native=OUT/'deddrop-M4-high-fidelity-review.blend'", "native=OUT/'deddrop-M4-high-fidelity-review-refined-20261117.blend'"),
        ("(OUT/'detail-clearance.json')", "(OUT/'refined-detail-clearance-20261117.json')")
    ],
    'm4_contact_review.py': [
        ("native = BASE / 'deddrop-M4-high-fidelity-review.blend'", "native = BASE / 'deddrop-M4-high-fidelity-review-refined-20261117.blend'")
    ],
}.items():
    source = (ROOT / 'scripts/blender' / name).read_text()
    for old, new in replacements:
        assert old in source, (name, old)
        source = source.replace(old, new)
    assert 'deddrop-M4-high-fidelity-review-refined-20261117.blend' in source
    exec(compile(source, str(ROOT / 'scripts/blender' / name), 'exec'), globals(), globals())
