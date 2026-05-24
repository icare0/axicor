## 2024-05-24 - High-Contrast Text Overlays in Matplotlib
**Learning:** In dark-mode Matplotlib dashboards, overlay text (like keyboard shortcuts) placed directly on plot axes with low-contrast colors (e.g., '#444') becomes unreadable against underlying data grids or lines.
**Action:** Always use high-contrast colors (e.g., '#cccccc') and a semi-transparent dark bounding box (`bbox=dict(fc='#050505', alpha=0.8, ec='none')`) for text overlays to ensure readability and meet accessibility contrast standards.
