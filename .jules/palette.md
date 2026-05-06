## 2024-05-18 - Improve Keyboard Shortcut Readability in Dashboard
**Learning:** Overlay text directly on plot axes in dark-mode dashboards must use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to remain readable against underlying data grids.
**Action:** When adding text overlays to dark-mode plots, always include a semi-transparent bounding box and use high-contrast text to ensure accessibility against dynamic grid lines and data.
