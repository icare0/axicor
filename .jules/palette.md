## 2024-05-18 - Axicor Matplotlib Dashboard Text Contrast
**Learning:** Text overlays on matplotlib grids in Axicor's dark mode must have a contrasting color and a dark bounding box so that gridlines don't occlude the text.
**Action:** Always apply `bbox=dict(fc='#050505', alpha=0.8, ec='none')` and use `#cccccc` for secondary shortcut text on live dashboards.