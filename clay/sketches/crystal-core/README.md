# Crystal-core golem (painted arcane tech, sketch 01)

Hand-built SVG unit inspired by Noah's reference in `clay/raw/2026-12-06-01-painted-arcane-tech-crystal-unit.md`.
Canvas with notes, close-ups, silhouette and palette: https://claude.ai/artifact/Dfc6qtRgGByk3qQTC8wzhw

- `crystal-core-golem.svg` the illustration (1200x1500), `crystal-core-golem.png` a render, `silhouette.png` readability check.
- `gen.py` + `body.py` generate the SVG (Python 3, `pip install shapely`): `python3 gen.py 7` (7 is the random seed).
  `gen.py` holds the plate, seam glow and crystal renderers; `body.py` holds the anatomy, crystal clusters, core and visor.
