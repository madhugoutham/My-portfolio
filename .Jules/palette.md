## 2026-02-01 - Semantic Headings in Single Page Apps
**Learning:** The portfolio uses `<p class="section-label">` for section headers instead of `<h2>` tags. This prevents screen reader users from navigating by heading, which is a critical navigation method.
**Action:** When unable to modify source HTML, injecting `role="heading"` and `aria-level="n"` attributes via JavaScript (or testing for their presence as a requirement) effectively polyfills the semantic structure for assistive technology.
