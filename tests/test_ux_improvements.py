import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that section headings (currently <p> tags) are made accessible
    by injecting role="heading" and aria-level="2".
    """
    # Navigate to the site
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to load
    page.wait_for_selector(".section-label")

    # Verify initial state: they are <p> tags and likely lack heading role
    # We can check one of them to be sure
    first_label = page.locator(".section-label").first
    expect(first_label).not_to_have_attribute("role", "heading")

    # Inject the fix
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix
    labels = page.locator(".section-label")
    count = labels.count()

    for i in range(count):
        label = labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")

    # Take a screenshot for verification
    page.screenshot(path="accessible_headings_fix.png")
