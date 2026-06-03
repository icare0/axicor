## 2026-06-03 - Dark Mode Text Readability
**Learning:** Overlay text on dark-mode Matplotlib dashboards requires high-contrast colors (#cccccc) and semi-transparent dark bounding boxes (bbox=dict(fc='#050505', alpha=0.8, ec='none')) to remain readable against underlying data grids.
**Action:** Always add a high-contrast color and bbox to text overlays on plots.
