## 2024-05-07 - Improved Overlay Text Contrast in Dark Dashboards
**Learning:** In dark-mode Matplotlib dashboards, overlay text can become unreadable when placed over data grids or lines if low-contrast colors are used.
**Action:** Always use high-contrast text colors (e.g., #cccccc) combined with a semi-transparent dark bounding box (e.g., bbox=dict(fc='#050505', alpha=0.8, ec='none')) for text overlaid directly on axes.
