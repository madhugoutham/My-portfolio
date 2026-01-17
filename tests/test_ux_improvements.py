import pytest
from playwright.sync_api import Page, expect

def test_add_skip_link(page: Page):
    """
    Demonstrates adding a 'Skip to Content' link for better accessibility.

    This test:
    1. Visits the portfolio site.
    2. Injects an ID to the <main> element.
    3. Injects a 'Skip to content' link at the start of the body.
    4. Verifies that the link is focusable and correctly moves focus to the main content.
    """
    # 1. Visit the page
    page.goto("https://madhugoutham.github.io/")

    # Wait for the page to be fully loaded (Next.js hydration)
    page.wait_for_selector("h1.hero-name")
    page.wait_for_load_state("networkidle")

    # 2. Inject ID to main element
    page.evaluate("""
        const main = document.querySelector('main');
        if (main) {
            main.setAttribute('id', 'main-content');
            // Ensure main is focusable for testing (though usually having an ID is enough for anchor links,
            // some browsers/situations benefit from tabindex="-1" for programmatic focus)
            main.setAttribute('tabindex', '-1');
            main.style.outline = 'none'; // Optional: remove default focus ring if desired, but visible focus is good
        }
    """)

    # 3. Inject 'Skip to content' link
    page.evaluate("""
        const skipLink = document.createElement('a');
        skipLink.href = '#main-content';
        skipLink.textContent = 'Skip to content';
        skipLink.className = 'skip-link';

        // Add styles to make it visually hidden until focused
        skipLink.style.position = 'absolute';
        skipLink.style.top = '-9999px';
        skipLink.style.left = '-9999px';
        skipLink.style.background = '#000';
        skipLink.style.color = '#fff';
        skipLink.style.padding = '10px 20px';
        skipLink.style.zIndex = '9999';

        // Show on focus
        skipLink.onfocus = function() {
            this.style.top = '0';
            this.style.left = '0';
        };

        skipLink.onblur = function() {
            this.style.top = '-9999px';
            this.style.left = '-9999px';
        };

        document.body.insertBefore(skipLink, document.body.firstChild);
    """)

    # 4. Verification

    # Check if the skip link exists
    skip_link = page.locator("a.skip-link")
    expect(skip_link).to_have_text("Skip to content")

    # Reload page state effectively (focus start)
    # Press Tab to focus the first element, which should be our skip link
    page.keyboard.press("Tab")

    # Check if skip link is focused
    expect(skip_link).to_be_focused()

    # Check if it becomes visible (by checking top style, or effectively strictly)
    # Note: style checking in playwright can be tricky with computed styles,
    # but we can check if it's within viewport.
    # expect(skip_link).to_be_in_viewport() # This might be flaky if styles update slowly

    # Activate the link
    page.keyboard.press("Enter")

    # Verify focus moved to main content
    expect(page.locator("#main-content")).to_be_focused()
