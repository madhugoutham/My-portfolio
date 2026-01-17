# Palette's Journal

## 2025-02-19 - Skip to Content Link
**Learning:** The application lacks a "Skip to Content" link, which is critical for keyboard accessibility. However, the `<main>` element does not have an ID, making it difficult to link to.
**Action:** When implementing this in the actual codebase, ensure the `<main>` element is given an ID (e.g., `id="main-content"`) and `tabindex="-1"` to ensure robust focus management when the skip link is activated.
