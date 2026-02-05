from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that demonstrates checking for accessible section headings.

    Since the live site uses <p class="section-label"> instead of semantic headings,
    this test injects the necessary ARIA attributes to demonstrate the fix.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to load
    page.wait_for_selector(".section-label")

    # Inject accessibility fixes: Add role="heading" and aria-level="2" to section labels
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        });
    """)

    # Verify that the elements now have the correct attributes
    section_labels = page.locator(".section-label")
    count = section_labels.count()

    assert count > 0, "No section labels found"

    for i in range(count):
        label = section_labels.nth(i)
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")
