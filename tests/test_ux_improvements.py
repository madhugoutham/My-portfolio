import pytest
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Verifies that section headings (currently implemented as <p> tags)
    can be made accessible by injecting role="heading" and aria-level="2".
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to load
    page.wait_for_load_state("networkidle")

    # Locate the section labels
    # We expect "Experience" and "Projects" to be section labels
    experience_section = page.get_by_text("Experience", exact=True)
    projects_section = page.get_by_text("Projects", exact=True)

    # Verify they exist and are NOT currently accessible as headings
    expect(experience_section).to_be_visible()
    expect(projects_section).to_be_visible()

    # Verify they are NOT headings initially
    expect(page.get_by_role("heading", name="Experience")).to_have_count(0)
    expect(page.get_by_role("heading", name="Projects")).to_have_count(0)

    # Inject the fix: Add role="heading" and aria-level="2" to all elements with class .section-label
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix: They should now be accessible as headings
    expect(page.get_by_role("heading", name="Experience")).to_be_visible()
    expect(page.get_by_role("heading", name="Projects")).to_be_visible()

    # Take a screenshot to document the state
    page.screenshot(path="accessible_headings.png")
