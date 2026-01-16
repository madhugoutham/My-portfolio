# Palette's Journal

## 2025-02-23 - Missing Skip Link & Hydration Challenges
**Learning:** Next.js hydration can aggressively overwrite DOM injections. When implementing runtime UX fixes via Playwright (like injecting a skip-to-content link), we must wait for `networkidle` and potentially retry the injection to ensure it sticks.
**Action:** Always use `page.wait_for_load_state("networkidle")` before injecting UI elements, and include a retry mechanism or verify persistence after a short delay.

## 2025-02-23 - Skip Link Implementation
**Learning:** Skip links are essential for keyboard users but often missing. Injecting one requires:
1. An anchor tag as the first body child.
2. An ID on the main content container.
3. CSS to visually hide it until focused (`clip: rect(0,0,0,0)` pattern).
4. `tabindex="-1"` on the target container to ensure focus moves correctly when the link is activated.
**Action:** Reuse the CSS pattern for "visually hidden" in future accessibility fixes.
