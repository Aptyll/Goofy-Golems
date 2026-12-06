# Crystal-core golem, painted pass (sketch 02)

Noah asked for paint instead of vector art. This pass is raster, made in two stages:

1. `python3 render.py` builds a shaded block-in (`target.png`): chiseled boulders with flat facets
   (height = min of edge planes), dark purple cracks, crystal prisms, glow and highlight maps.
   `layout.py` holds the boulders, `compose.py` the draw order and crystals, `crystals.py` the crystal painter.
2. `python3 paint.py` repaints it with simulated brush strokes (layered passes from big to small brushes,
   strokes follow the image's edge directions, bristle texture), then `python3 finish.py` adds glow,
   crystal highlights, a crisp silhouette and grain.

Needs numpy, scipy, pillow. Canvas: https://claude.ai/artifact/Dfc6qtRgGByk3qQTC8wzhw
