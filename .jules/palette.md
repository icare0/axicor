## 2024-05-21 - Matplotlib Overlay Readability
**Learning:** Overlay text directly on plot axes in dark-mode Matplotlib dashboards must use high-contrast colors (e.g., #cccccc) and a semi-transparent dark bounding box to remain readable against underlying data grids.
**Action:** Always wrap HUD or helper text with `bbox=dict(fc='#050505', alpha=0.8, ec='none')` and use light gray text colors.