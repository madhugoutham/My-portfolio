# Palette's Journal

Your journal is NOT a log - only add entries for CRITICAL UX/accessibility learnings.

⚠️ ONLY add journal entries when you discover:
- An accessibility issue pattern specific to this app's components
- A UX enhancement that was surprisingly well/poorly received
- A rejected UX change with important design constraints
- A surprising user behavior pattern in this app
- A reusable UX pattern for this design system

❌ DO NOT journal routine work like:
- "Added ARIA label to button"
- Generic accessibility guidelines
- UX improvements without learnings

Format: `## YYYY-MM-DD - [Title]
**Learning:** [UX/a11y insight]
**Action:** [How to apply next time]`

## 2024-05-22 - Non-semantic Section Headers
**Learning:** The application uses `<p class="section-label">` for section headers instead of semantic `<h2>` tags. This makes the page structure inaccessible to screen reader users who rely on heading navigation.
**Action:** Injected `role="heading"` and `aria-level="2"` via Playwright tests to demonstrate the fix without modifying source code directly.
