## 2024-05-28 - Improve Matplotlib Dashboard Text Contrast
**Learning:** In dark-mode Matplotlib dashboards, overlay text with low-contrast colors (like `#444`) on dark backgrounds can be unreadable against data grids.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to ensure text remains readable and accessible.
