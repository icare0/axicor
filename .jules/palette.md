## 2024-05-24 - High-Contrast Overlays in Dark-Mode Matplotlib Dashboards
**Learning:** Text placed directly over data grids in dark-mode Matplotlib dashboards often becomes illegible (especially if using mid-tones like `#444` which blend into both dark backgrounds and plotted data lines).
**Action:** When overlaying text on plot axes (like instructions or status indicators), always use high-contrast colors (e.g., `#cccccc`) and include a semi-transparent dark bounding box (`bbox=dict(fc="#050505", alpha=0.8, ec="none")`) to ensure consistent readability regardless of the underlying data.
