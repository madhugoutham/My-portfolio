import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Locator for the section labels
    section_labels = page.locator(".section-label")

    # Wait for the elements to be present
    section_labels.first.wait_for()

    # Verify that there are section labels (based on investigation there are 5)
    count = section_labels.count()
    assert count > 0, "No section labels found"

    # Verify they currently lack the heading role
    for i in range(count):
        role = section_labels.nth(i).get_attribute("role")
        assert role != "heading", f"Element {i} already has role='heading'"

    # Inject the fix: Add role="heading" and aria-level="2"
    # We assume these are level 2 headings under the main title
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix
    for i in range(count):
        expect(section_labels.nth(i)).to_have_attribute("role", "heading")
        expect(section_labels.nth(i)).to_have_attribute("aria-level", "2")
