## 2026-01-11 - Interactive Divs Missing Roles
**Learning:** Found an interactive component (AMGR card) using `div` with `tabindex="0"` and `cursor-pointer` but missing `role="button"` and `aria-label`. This pattern hurts screen reader accessibility as users don't know the element is interactive.
**Action:** Always check interactive `div`s for proper roles or prefer semantic `<button>` elements. When testing, look for `cursor-pointer` on non-interactive tags.
