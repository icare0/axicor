
## 2024-05-18 - High Contrast Overlay Text
**Learning:** Text rendered over dark-mode Matplotlib axes requires both a high-contrast color (like #cccccc) and a semi-transparent bounding box to remain readable over data lines or grids.
**Action:** Always wrap HUD or help text in `bbox=dict(fc='#050505', alpha=0.8, ec='none')` and use a high-contrast color when plotting on Axicor dark dashboards.
