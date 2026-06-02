## 2026-06-02 - Improve Shortcut Hint Readability in Dark Mode Dashboard
**Learning:** In dark-mode Matplotlib dashboards, overlay text directly on plot axes can become unreadable if it blends with the dark background or data grids (e.g., using a dark gray color like `#444` on a black background).
**Action:** When adding overlay text to dark-mode plots, always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to ensure it remains legible against any underlying visual elements.
