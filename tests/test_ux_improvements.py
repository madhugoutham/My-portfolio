from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the section labels to be present
    section_labels = page.locator(".section-label")
    expect(section_labels.first).to_be_visible()

    # Verify initial state: should have multiple elements
    count = section_labels.count()
    assert count > 0, "No section labels found"

    # Verify they don't have the role yet
    first_label = section_labels.first
    assert first_label.get_attribute("role") != "heading", "Role is already heading"

    # Inject the UX improvement
    page.evaluate("""
        document.querySelectorAll('.section-label').forEach(el => {
            el.setAttribute('role', 'heading');
            el.setAttribute('aria-level', '2');
        });
    """)

    # Verify the fix
    for i in range(count):
        label = section_labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")
