# Palette's Journal

This journal records CRITICAL UX and accessibility learnings.

## 2025-02-18 - Semantic Headings in Single Page Apps
**Learning:** Next.js/React apps often use styled `<p>` or `<div>` tags for section headers instead of semantic `<h1>`-`<h6>` tags, which breaks the document outline for screen readers. Users navigating by headings will miss major content sections.
**Action:** Always verify section headers with accessibility tools or inspection. When unable to change source, injecting `role="heading"` and `aria-level` is a valid runtime fix for accessibility testing/demonstration.
