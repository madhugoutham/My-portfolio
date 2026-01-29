## 2025-02-23 - Semantic Headings vs Styled Paragraphs
**Learning:** Using styled `<p>` tags for section headers breaks screen reader navigation, as users cannot jump between sections using heading shortcuts.
**Action:** Always verify section headers use semantic heading tags (`<h1>`-`<h6>`) or valid ARIA roles (`role="heading"`), even if they look like headings visually.
