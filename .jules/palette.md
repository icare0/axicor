## 2024-05-18 - Improved Matplotlib Helper Text Accessibility in Dark Mode Dashboards
**Learning:** In dark-mode Matplotlib dashboards (like `live_dashboard.py`), helper text (`#444`) directly overlaid on data grids often lacks contrast, making it difficult to read and reducing usability.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) to ensure text overlaid on plots is accessible against moving underlying data points.
