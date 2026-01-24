## 2024-05-23 - Section Headers as Paragraphs
**Learning:** The application uses `<p class="section-label">` for major content sections ("Experience", "Projects", etc.) instead of semantic heading tags. This prevents screen reader users from navigating the document outline efficiently.
**Action:** Inject `role="heading"` and `aria-level="2"` attributes to these elements at runtime to restore semantic structure without altering the visual design or risking layout breakage associated with tag replacement.
