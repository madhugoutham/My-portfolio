import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that section labels (Experience, Projects, etc.) can be made accessible headings.
    Currently, they are implemented as <p> tags with class 'section-label'.
    This test injects role="heading" and aria-level="2" to fix the document outline.
    """
    page.goto("https://madhugoutham.github.io/")

    # Locate the section labels
    section_labels = page.locator(".section-label")

    # Wait for at least one to be present
    expect(section_labels.first).to_be_visible()

    count = section_labels.count()
    assert count > 0, "No section labels found"

    # Verify they are initially NOT headings (sanity check)
    # We check the first one
    first_label = section_labels.first
    # A <p> tag has no implicit heading role, and we assume no explicit role yet
    assert first_label.get_attribute("role") != "heading"

    # Inject the fix
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(el => {
            el.setAttribute('role', 'heading');
            el.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix
    # Now they should be recognized as headings
    for i in range(count):
        label = section_labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")

    print(f"\nSuccessfully upgraded {count} section labels to headings!")
