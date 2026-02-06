## 2026-02-06 - Semantic Headings via Class Names
**Learning:** The application uses `<p class="section-label">` for section headings instead of semantic heading tags (h1-h6), which hinders screen reader navigation.
**Action:** When auditing React/Next.js apps, specifically check for "label" classes acting as headings and enforce `role="heading"` and `aria-level` attributes if semantic tags cannot be used.

## 2024-05-22 - Codebase Constraints & Patching
**Learning:** In environments where source code is inaccessible (e.g., verification-only repos), UX fixes must be architected as external "patch" files (JS) injected via Playwright, separating the fix logic from the test assertion logic.
**Action:** Use the `patches/` directory pattern to store runtime fix scripts to maintain clean separation of concerns.
