## 2025-02-18 - Missing Skip Link in Portfolios
**Learning:** Single-page portfolios often neglect "Skip to content" links, forcing keyboard users to tab through navigation (and sometimes social icons) repeatedly.
**Action:** When auditing portfolios, always check for the first tabbable element being a skip link. Use `tabindex="-1"` on the main container target to ensure programmatic focus works reliably across browsers.
