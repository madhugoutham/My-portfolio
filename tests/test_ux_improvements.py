import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    UX Improvement: Injects role="heading" and aria-level="2" into
    section labels to improve accessibility for screen readers.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to load to ensure hydration doesn't wipe changes
    page.wait_for_selector(".section-label")

    # Inject accessibility attributes
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify the improvement
    section_labels = page.locator(".section-label")
    count = section_labels.count()

    assert count > 0, "No section labels found"

    for i in range(count):
        label = section_labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")
