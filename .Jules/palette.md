## 2025-02-18 - [Semantic Headings Missing]
**Learning:** The application uses `<p class="section-label">` for major section headers (Experience, Projects, etc.) instead of semantic heading tags (`<h2>`, `<h3>`). This prevents screen reader users from navigating by heading structure, a critical accessibility violation.
**Action:** In future updates or rewrites, ensure semantic tags are used. For now, inject `role="heading"` and `aria-level="2"` to bridge the gap.
