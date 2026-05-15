## 2024-05-15 - Dark Mode Contrast and Plot Overlays
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text (such as shortcut hints) directly on plot axes lacks sufficient contrast against data grids when using medium-dark colors like `#444`.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to remain readable against underlying data grids.
