import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that injects role="heading" and aria-level="2" into section labels
    to improve accessibility, making them semantic headings.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the page to be ready (ensure hydration/rendering is complete)
    # Waiting for the "Experience" text to appear ensures content is loaded
    page.get_by_text("Experience", exact=True).wait_for()

    # Verify state BEFORE fix: They should NOT be headings yet
    # This ensures we are testing the right thing and the site hasn't been fixed independently
    # We expect this to fail if we asserted they ARE headings, so we assert count is 0 for these specific headings
    expect(page.get_by_role("heading", name="Experience")).to_have_count(0)

    # Inject the fix: Add role="heading" and aria-level="2" to elements with class "section-label"
    page.evaluate("""
        () => {
            const labels = document.querySelectorAll('.section-label');
            labels.forEach(label => {
                label.setAttribute('role', 'heading');
                label.setAttribute('aria-level', '2');
            });
        }
    """)

    # Verify state AFTER fix: They SHOULD be recognized as headings
    # We check for the specific section headers we identified
    sections = ["Experience", "Projects", "Contact", "Impact"]

    for section in sections:
        heading = page.get_by_role("heading", name=section)
        expect(heading).to_be_visible()
        # Ensure it has the correct level (although get_by_role doesn't filter by level strictly unless specified,
        # we can check the attribute or assume role recognition implies success)
        expect(heading).to_have_attribute("aria-level", "2")
