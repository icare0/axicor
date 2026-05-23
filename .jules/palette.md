## 2024-10-24 - High-Contrast Text Overlays in Matplotlib
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text directly on plot axes can become unreadable when it overlaps with underlying data grids or line plots, especially if low contrast colors (like #444) are used on dark backgrounds (#050505).
**Action:** Always use high-contrast colors (e.g., `#cccccc` or `#ffffff`) and wrap text in a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to ensure it remains legible regardless of the dynamic data rendered underneath.
