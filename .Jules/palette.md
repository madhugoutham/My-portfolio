## 2025-02-18 - Semantic Headings vs Styled Text
**Learning:** The "Experience" and "Projects" sections used `<p class="section-label">` instead of semantic heading tags (`<h2>`). This makes navigation difficult for screen reader users who rely on heading structures to skim content.
**Action:** Always verify that section headers use `<h1>` through `<h6>` tags. If styling constraints force the use of other tags, ensure `role="heading"` and `aria-level` are manually applied.
