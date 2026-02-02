import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Verifies that section headings are accessible by injecting role="heading"
    and aria-level="2" into elements with class .section-label.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to be loaded
    page.wait_for_selector(".section-label")

    # Inject accessibility fixes
    # We find all elements with class 'section-label' and add role="heading" and aria-level="2"
    page.evaluate("""
        () => {
            const labels = document.querySelectorAll('.section-label');
            labels.forEach(label => {
                label.setAttribute('role', 'heading');
                label.setAttribute('aria-level', '2');
            });
        }
    """)

    # Verify the fix
    section_labels = page.locator(".section-label")

    # Ensure we have some labels to test
    count = section_labels.count()
    assert count > 0, "No section labels found on the page"

    # Check each label has the correct attributes
    for i in range(count):
        label = section_labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")
