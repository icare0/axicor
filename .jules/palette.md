## 2024-05-25 - Matplotlib Dark Dashboard Text Overlay Readability
**Learning:** In Axicor's dark-mode Matplotlib dashboards, overlay text (like keyboard instructions) placed directly on plot axes becomes unreadable against the data grid if low-contrast colors (e.g., `#444`) are used without a background block.
**Action:** Always use high-contrast colors (e.g., `#cccccc`) and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for text overlays to maintain readability against underlying plot data.
