## 2026-01-22 - Semantic Headings in Portfolio
**Learning:** The portfolio uses `<p>` tags for major section headers ("Experience", "Projects", etc.) instead of semantic headings (`<h2>`, `<h3>`). This forces screen reader users to navigate the entire page content sequentially rather than jumping by section.
**Action:** Always verify semantic structure of headings using browser dev tools or Playwright `get_by_role('heading')` queries. Future updates should prioritize replacing structural `<p>` tags with appropriate heading levels.
