## 2025-02-14 - Injection Timing Issues
**Learning:** Injecting DOM elements immediately after `page.goto` can fail if hydration or other scripts overwrite the body.
**Action:** Wait for `networkidle` or a specific element to be visible before injecting scripts.
