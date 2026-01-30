## 2025-02-18 - Broken Document Outline via Class-Based Styling
**Learning:** Developers often replicate heading styles using classes like `.section-label` on `<p>` tags, which breaks the document structure for screen reader users who navigate by headings.
**Action:** Always check the accessibility tree or use tools like `aria-level` verification when encountering custom heading classes. Inject semantic roles where source code access is restricted.
