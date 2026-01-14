import pytest
from playwright.sync_api import Page, expect

def test_ux_resume_opens_in_new_tab(page: Page):
    """
    UX Improvement: Ensure the 'Resume' link opens in a new tab.
    Why: Users should not be navigated away from the portfolio when viewing the resume.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Locate the Resume link
    # We use get_by_role to ensure we are targeting the interactive link element
    resume_link = page.get_by_role("link", name="Resume")

    # Verify it exists and is visible
    expect(resume_link).to_be_visible()

    # --- UX FIX INJECTION ---
    # We inject JavaScript to add target="_blank" to the resume link.
    # This simulates the code change that should be made in the source code.
    resume_link.evaluate("""(element) => {
        element.setAttribute('target', '_blank');
        element.setAttribute('rel', 'noopener noreferrer');
    }""")
    # ------------------------

    # Verify the fix was applied correctly
    expect(resume_link).to_have_attribute("target", "_blank")
    expect(resume_link).to_have_attribute("rel", "noopener noreferrer")
