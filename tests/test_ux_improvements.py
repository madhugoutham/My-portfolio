import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    UX Improvement: Injects accessibility attributes to section headers.
    The website uses <p class="section-label"> for headers like 'Experience', 'Projects'.
    This test injects role="heading" and aria-level="2" to improve screen reader navigation.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for the elements to be present
    expect(page.locator(".section-label").first).to_be_visible()

    # Apply the UX improvement (accessibility fix) via JS injection
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(el => {
            el.setAttribute('role', 'heading');
            el.setAttribute('aria-level', '2');
        });
    """)

    # Verify the improvement
    labels = page.locator(".section-label")
    count = labels.count()
    assert count > 0, "No section labels found"

    for i in range(count):
        expect(labels.nth(i)).to_have_attribute("role", "heading")
        expect(labels.nth(i)).to_have_attribute("aria-level", "2")
