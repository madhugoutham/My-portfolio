## 2026-01-19 - Semantic HTML for Section Headers
**Learning:** Section headers ("Experience", "Projects", etc.) were implemented as `<p>` tags instead of proper heading tags (`<h2>`, `<h3>`). This makes it difficult for screen reader users to navigate the content structure.
**Action:** Ensure all section titles use semantic heading tags to define the document hierarchy clearly. If source code access is restricted, use ARIA roles as a fallback.
