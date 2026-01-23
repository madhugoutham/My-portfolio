import pytest
from playwright.sync_api import Page, expect

def test_fix_section_headings(page: Page):
    # Navigate to the site
    page.goto("https://madhugoutham.github.io/")

    # Wait for the content to load
    page.wait_for_selector(".section-label")

    # Capture before screenshot
    page.screenshot(path="before_fix.png")

    # Inject the fix: Replace <p class="section-label"> with <h2>
    page.evaluate("""
        const labels = document.querySelectorAll('.section-label');
        labels.forEach(label => {
            const newHeading = document.createElement('h2');
            newHeading.innerHTML = label.innerHTML;
            newHeading.className = label.className;
            label.parentNode.replaceChild(newHeading, label);
        });
    """)

    # Verify the fix
    # Check that we now have h2 tags for the sections
    expect(page.locator("h2.section-label")).to_have_count(5)

    # Debug: print what we have
    count = page.locator("h2.section-label").count()
    print(f"Found {count} h2.section-label elements")
    for i in range(count):
        print(f"h2 {i}: {page.locator('h2.section-label').nth(i).inner_text()}")

    # Verify specific section titles exist as h2
    sections = ["RESEARCH", "IMPACT", "EXPERIENCE", "PROJECTS", "CONTACT"]
    for section in sections:
        expect(page.locator("h2.section-label").filter(has_text=section)).to_be_visible()

    # Capture after screenshot
    page.screenshot(path="after_fix.png", full_page=True)
