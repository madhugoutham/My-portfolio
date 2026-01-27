## 2026-01-27 - Semantic Heading Absence
**Learning:** The portfolio site relies on visual styling (`<p class="section-label">`) for document structure rather than semantic HTML headings (`<h2>`). This breaks navigation for screen reader users.
**Action:** Future tests/fixes must explicitly inject `role="heading"` and `aria-level` attributes into these elements to restore document outline accessibility.
