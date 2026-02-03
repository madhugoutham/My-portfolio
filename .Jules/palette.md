## 2026-02-03 - Implicit Section Headings
**Learning:** The portfolio uses `<p class="section-label">` for major sections like "Experience" and "Projects". While visually distinct, these are invisible to screen reader navigation, forcing users to scan the entire page content to find specific sections.
**Action:** When visual design uses non-heading tags for typographic reasons, always enforce semantics using `role="heading"` and appropriate `aria-level`.
