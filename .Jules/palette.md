## 2026-02-05 - Missing Semantic Headings
**Learning:** The application uses `<p class="section-label">` for section headers ("Experience", "Projects", etc.) instead of semantic `<h>` tags. This prevents screen reader users from navigating by heading, which is a primary navigation method.
**Action:** Always check heading hierarchy using tools or inspection. When modifying source is impossible, use runtime injection (JS) to add `role="heading"` and `aria-level` to restore semantic structure for testing and verification.
