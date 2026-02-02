## 2026-02-02 - Non-Semantic Section Headings
**Learning:** The application uses `<p class="section-label">` for section headers instead of semantic `<h2>` tags, creating a significant navigation barrier for screen reader users.
**Action:** When source code access is unavailable, identifying consistent class names like `.section-label` allows for reliable runtime injection of `role="heading"` and `aria-level` attributes to restore semantic structure.
