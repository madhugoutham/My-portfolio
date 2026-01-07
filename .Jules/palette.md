## 2024-05-23 - Broken Test Environment
**Learning:** The test suite was pointing to a non-existent URL (`/My-portfolio`), causing tests to validate a 404 page instead of the actual application.
**Action:** When working in test-only repositories, first verify the target environment is accessible and correct before implementing UX checks.
