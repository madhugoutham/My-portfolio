## 2025-02-14 - Skip Link Pattern
**Learning:** Keyboard-only users cannot bypass navigation on the portfolio site because standard skip links are missing.
**Action:** Inject a "Skip to Content" link at the top of `<body>` via Playwright during testing. Ensure the target (e.g., `<main>`) has `tabindex="-1"` and an ID, as React/Next.js apps often miss this. This pattern is reusable for testing accessibility fixes without source access.
