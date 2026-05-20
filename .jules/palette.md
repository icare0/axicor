## 2024-05-20 - Dark Mode Matplotlib Dashboard Contrast
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text without a bounding box can become unreadable against data grids, especially when using low-contrast colors like `#444`.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for text overlaid directly on plot axes to ensure accessibility and readability.
