# Palette's Journal

## 2025-02-18 - [Runtime Accessibility Injection]
**Learning:** Since we cannot modify the application source code directly, we must use Playwright to inject accessibility fixes (like `role="heading"`) at runtime. This allows us to improve the user experience and verify the fixes even without source access.
**Action:** When identifying UX issues, create a test that reproduces the issue, injects the fix using `page.evaluate`, and verifies the improved state.
