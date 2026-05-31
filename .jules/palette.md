## 2024-06-01 - High-contrast text and bounding boxes in dark-mode Matplotlib dashboards
**Learning:** Overlay text on dark-mode Matplotlib dashboards must use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to remain readable against underlying data grids.
**Action:** Always ensure footer/controls text on plots has sufficient contrast and a protective bounding box to prevent overlapping lines from obscuring the text.
