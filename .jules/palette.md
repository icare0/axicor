## 2026-06-01 - High Contrast Matplotlib Text
**Learning:** In dark-mode Matplotlib dashboards, overlay text directly on plot axes must use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box to remain readable against underlying data grids.
**Action:** Always add `bbox=dict(fc='#050505', alpha=0.8, ec='none')` and use light colors when adding text to data plots.
