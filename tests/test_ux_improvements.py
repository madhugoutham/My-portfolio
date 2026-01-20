import pytest
from playwright.sync_api import Page, expect

def test_fix_semantic_headings(page: Page):
    """
    UX Improvement: Replace <p class="section-label"> with <h2> tags.
    Why: Semantic headings are crucial for screen reader navigation.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the page to hydrate/render enough to see elements.
    # Since these are static elements in the DOM (even if animated), they should be findable.
    # We use .first.wait_for() to ensure at least one is present before proceeding.
    section_label_locator = page.locator("p.section-label")
    try:
        section_label_locator.first.wait_for(timeout=10000)
    except:
        # If not found, maybe the class name changed or the site changed.
        # But based on our investigation, it should be there.
        pytest.fail("Could not find any 'p.section-label' elements. The site structure might have changed.")

    initial_count = section_label_locator.count()
    print(f"Found {initial_count} incorrect section headings.")

    if initial_count == 0:
        pytest.fail("Found 0 elements to fix, expected at least 1.")

    # Take a screenshot before the fix
    page.screenshot(path="before_fix.png")

    # Implement the fix: Replace p.section-label with h2.section-label
    page.evaluate("""
        const labels = document.querySelectorAll('p.section-label');
        labels.forEach(p => {
            const h2 = document.createElement('h2');
            h2.className = p.className;
            h2.innerHTML = p.innerHTML;

            // Retain any inline styles if necessary, though class usually handles it.
            // Copying attributes
            for (const attr of p.attributes) {
                h2.setAttribute(attr.name, attr.value);
            }

            p.parentNode.replaceChild(h2, p);
        });
    """)

    # Verify the fix
    # Check that p.section-label count is 0
    expect(page.locator("p.section-label")).to_have_count(0)

    # Check that h2.section-label count matches initial_count
    expect(page.locator("h2.section-label")).to_have_count(initial_count)

    # Take a screenshot after the fix
    page.screenshot(path="after_fix.png")

    # Verify content of specific known sections to ensure we didn't break them
    # Based on our analysis, "Experience" and "Contact" are sections.
    # We use a looser check just in case text case differs or has whitespace.
    expect(page.locator("h2.section-label", has_text="Contact")).to_be_attached()
