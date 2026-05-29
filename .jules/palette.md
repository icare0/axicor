## 2024-05-29 - Improve readability of Matplotlib dashboard overlays
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text on plot axes with low-contrast colors (e.g. `#444`) becomes unreadable against underlying data grids `#111`.
**Action:** Always use high-contrast colors like `#cccccc` and a semi-transparent dark bounding box `bbox=dict(fc='#050505', alpha=0.8, ec='none')` for text directly on plot axes.
