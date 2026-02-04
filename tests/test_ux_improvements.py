import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Verify that section labels are NOT initially headings
    # We use a try-except block or expect().not_to_be_visible()
    # "Experience" is a known section label
    expect(page.get_by_role("heading", name="Experience")).not_to_be_visible()

    # Inject fix: Add role="heading" and aria-level="2" to all elements with class .section-label
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify that the sections are now accessible as headings
    # We check for a few key sections identified during inspection
    expect(page.get_by_role("heading", name="Experience")).to_be_visible()
    expect(page.get_by_role("heading", name="Projects")).to_be_visible()
    expect(page.get_by_role("heading", name="Contact")).to_be_visible()
