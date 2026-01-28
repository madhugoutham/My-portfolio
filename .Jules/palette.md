# Palette's Journal

Critical UX and accessibility learnings.

## 2025-02-18 - Semantic Headings vs Paragraphs
**Learning:** The application uses `<p class="section-label">` for section headers ("Experience", "Projects"). This fails WCAG guidelines as screen readers cannot navigate by structure, treating them as plain text.
**Action:** Always use `<h1>` through `<h6>` for section titles. If visual styling requires otherwise, strictly apply `role="heading"` and `aria-level="n"` to restore semantic value.
