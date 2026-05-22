## 2024-05-23 - High-Contrast Overlays in Dark Dashboards
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text directly on plot axes with low contrast (e.g., `#444`) is difficult to read against data grids and dark backgrounds.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for text to remain readable against underlying data.
