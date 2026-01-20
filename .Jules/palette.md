## 2025-02-23 - Section Headers as Paragraphs
**Learning:** Found section headers ("Experience", "Projects") implemented as `<p>` tags instead of semantic `<h2>` headings. This prevents screen reader users from navigating by heading, which is a primary navigation method.
**Action:** Always use semantic heading tags (`h1`-`h6`) for section titles. If visual styling dictates a different look, use CSS, not non-semantic tags.
