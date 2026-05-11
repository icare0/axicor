## 2026-05-11 - Matplotlib Overlay Text Readability in Dark Mode
**Learning:** In Axicor's dark-mode Matplotlib dashboards (like `live_dashboard.py`), overlay text directly on plot axes using low-contrast colors (like `#444`) becomes completely unreadable against underlying data grids or lines.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for UI text overlays over active plot areas.
