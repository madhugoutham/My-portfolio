import pytest
from playwright.sync_api import Page, expect

def test_fix_section_headings(page: Page):
    """
    UX Improvement: Convert section labels from <p> to accessible headings.

    Problem:
    Sections like "Experience", "Projects", etc., are implemented as <p> tags,
    making them invisible to screen reader navigation menus.

    Solution:
    Inject `role="heading"` and `aria-level="2"` to these elements.
    """

    # Navigate to the page
    page.goto("https://madhugoutham.github.io/")

    # Sections to fix
    sections = ["Experience", "Projects", "Contact", "Research", "Impact"]

    # Verify they are initially NOT headings (just to prove the test is testing something)
    # This assumes the page hasn't been fixed in source yet.
    # We check that there are no headings with these names.
    for section in sections:
        expect(page.get_by_role("heading", name=section, exact=True)).to_have_count(0)

    # Apply the fix using page.evaluate
    # We find p tags with class 'section-label' and exact text match, then add attributes.
    page.evaluate("""
        () => {
            const sections = ["Experience", "Projects", "Contact", "Research", "Impact"];
            const labels = document.querySelectorAll('.section-label');
            labels.forEach(el => {
                if (sections.includes(el.textContent.trim())) {
                    el.setAttribute('role', 'heading');
                    el.setAttribute('aria-level', '2');
                }
            });
        }
    """)

    # Verify the fix
    for section in sections:
        # Now they should be reachable by get_by_role('heading')
        expect(page.get_by_role("heading", name=section, exact=True)).to_be_visible()
