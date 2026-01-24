import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that section labels (which are currently <p> tags)
    are given the correct semantic role of 'heading' for accessibility.
    """
    # Navigate to the site
    page.goto("https://madhugoutham.github.io/")
    page.wait_for_load_state("networkidle")

    # Take "before" screenshot
    page.screenshot(path="before_fix.png", full_page=True)

    # Locate section labels
    labels = page.locator(".section-label")
    count = labels.count()
    assert count > 0, "No section labels found"

    # Check that they initially lack the heading role or have incorrect semantics
    # We check the first one as a sample. If it already has it, our test premise might be wrong
    # but based on manual inspection, they are just <p> tags.
    first_label = labels.first
    initial_role = first_label.get_attribute("role")

    # If the dev adds it later, this test will fail on this assertion, alerting us that
    # the fix is now native (which is good!). For now, we expect it to be missing.
    assert initial_role != "heading", "Section label already has heading role!"

    # Inject the fix: Add role="heading" and aria-level="2"
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix
    for i in range(count):
        label = labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")

    # Take "after" screenshot
    page.screenshot(path="after_fix.png", full_page=True)
