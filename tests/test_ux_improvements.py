import pytest
from playwright.sync_api import Page, expect

def test_fix_section_headings(page: Page):
    """
    Test that identifies section headers implemented as <p> tags and injects
    semantic heading roles to improve accessibility.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for hydration/content
    page.wait_for_load_state("networkidle")

    # Take before screenshot
    page.screenshot(path="before_fix.png")

    # Verify initial state for one of the headers
    experience_header = page.get_by_text("Experience", exact=True).first
    expect(experience_header).to_be_visible()

    # Check tag name is P
    # We use a try-except block or simple assertion, but here we want to demonstrate the fix works
    # so we assert it is indeed a P tag first.
    tag_name = experience_header.evaluate("el => el.tagName")
    assert tag_name == "P", f"Expected 'Experience' to be a <p> tag, found {tag_name}"

    # Inject the fix
    # We look for exact matches for the section titles we identified
    page.evaluate("""
        () => {
            const sections = ["Experience", "Projects", "Research", "Impact", "Contact"];

            // Helper to modify element
            const fixHeading = (el) => {
                el.setAttribute('role', 'heading');
                el.setAttribute('aria-level', '2');
                el.style.outline = '2px dashed #4ade80'; // Visual indicator for screenshot
                el.style.position = 'relative';

                // Add a label for the screenshot
                const badge = document.createElement('span');
                badge.textContent = 'A11y Fix: role=heading';
                badge.style.position = 'absolute';
                badge.style.top = '-20px';
                badge.style.left = '0';
                badge.style.background = '#4ade80';
                badge.style.color = '#000';
                badge.style.fontSize = '10px';
                badge.style.padding = '2px 4px';
                badge.style.borderRadius = '4px';
                el.appendChild(badge);
            };

            const paragraphs = Array.from(document.querySelectorAll('p'));
            paragraphs.forEach(p => {
                if (sections.includes(p.textContent.trim())) {
                    fixHeading(p);
                }
            });

            // Also check for divs just in case, though we confirmed P
            const divs = Array.from(document.querySelectorAll('div'));
            divs.forEach(div => {
                 if (sections.includes(div.textContent.trim())) {
                    fixHeading(div);
                }
            });
        }
    """)

    # Verify the fix
    target_sections = ["Experience", "Projects", "Research", "Impact", "Contact"]

    for section in target_sections:
        # We need to be careful with get_by_text since we appended a badge.
        # But the badge is a child, so innerText of parent includes it?
        # Let's use filter or locator with text matching.
        # Actually, get_by_text with exact=True might fail if we added text node.
        # But we appended an element.

        # Let's use locators based on the original P tag which now has role heading
        header = page.get_by_role("heading", name=section)
        expect(header).to_be_visible()
        expect(header).to_have_attribute("aria-level", "2")

    # Scroll to one of the sections to make it visible in the screenshot
    projects_header = page.get_by_role("heading", name="Projects")
    projects_header.scroll_into_view_if_needed()

    # Take after screenshot
    page.screenshot(path="after_fix.png")
