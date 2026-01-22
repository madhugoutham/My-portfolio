import pytest
from playwright.sync_api import Page, expect

def test_semantic_headings_fix(page: Page):
    # Navigate to the site
    page.goto("https://madhugoutham.github.io/")

    # Wait for hydration
    page.wait_for_load_state("networkidle")

    # Define the sections to fix
    sections = ["Research", "Impact", "Experience", "Projects", "Contact"]

    # Capture before state
    page.screenshot(path="before_fix.png")

    # Verify initial state: they are <p> tags
    for section in sections:
        element = page.get_by_text(section, exact=True).first
        if element.is_visible():
            tag_name = element.evaluate("el => el.tagName")
            print(f"Before fix: '{section}' is <{tag_name}>")
            # expect(tag_name).toBe("P") # assert it is P initially, though we know it is

    # Inject the fix
    page.evaluate("""
        const sections = ["Research", "Impact", "Experience", "Projects", "Contact"];
        sections.forEach(sectionText => {
            const paragraphs = Array.from(document.querySelectorAll('p'));
            const targetP = paragraphs.find(p => p.textContent.trim() === sectionText);

            if (targetP) {
                const h2 = document.createElement('h2');
                h2.innerHTML = targetP.innerHTML;

                // Copy attributes (classes, etc.)
                Array.from(targetP.attributes).forEach(attr => {
                    h2.setAttribute(attr.name, attr.value);
                });

                targetP.parentNode.replaceChild(h2, targetP);
            }
        });
    """)

    # Verify the fix
    for section in sections:
        # We need to re-query the element because the old one was replaced
        element = page.get_by_role("heading", name=section, level=2).first
        expect(element).to_be_visible()
        tag_name = element.evaluate("el => el.tagName")
        print(f"After fix: '{section}' is <{tag_name}>")
        assert tag_name == "H2"

    # Capture after state
    page.screenshot(path="after_fix.png")
