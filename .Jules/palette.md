## 2025-02-19 - Live Site Testing Constraints
**Learning:** The repository contains only tests, not the application source code. All tests run against the live production URL `https://madhugoutham.github.io/`.
**Action:** Any UX improvements must be implemented as Playwright tests that inject fixes at runtime (e.g., using `page.evaluate`) to demonstrate the solution.

## 2025-02-19 - Routing Configuration
**Learning:** Accessing subpaths like `/My-portfolio/` results in 404 errors. The site is served from the root `/`.
**Action:** Ensure tests and links point to the root domain.
