## 2024-05-12 - High-contrast text overlays in Matplotlib
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text with low contrast (like `#444`) on plot axes can become unreadable against underlying data grids and background colors.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for text overlaid directly on plots.
