## 2024-05-17 - Dashboard High-Contrast Text Overlays
**Learning:** In Axicor's dark-mode Matplotlib dashboards (like `live_dashboard.py`), overlay text plotted directly on plot axes using low-contrast colors (like `#444`) becomes unreadable against underlying data grids and lines.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to ensure text remains readable.
