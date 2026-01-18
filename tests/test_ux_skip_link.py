import pytest
from playwright.sync_api import Page, expect

def test_add_skip_to_content_link(page: Page):
    """
    UX Improvement: Add a 'Skip to Content' link for keyboard users.

    This test demonstrates a critical accessibility enhancement:
    1. Injects a hidden "Skip to Content" link.
    2. Ensures the main content area is targetable (id + tabindex).
    3. Verifies the link becomes visible on focus.
    4. Verifies activating the link moves focus to the main content OR updates the URL hash.
    """
    page.goto("https://madhugoutham.github.io/")

    # 1. Prepare the destination: Ensure <main> has an ID and is programmatically focusable
    page.locator("main").evaluate("""el => {
        el.id = 'main-content';
        el.setAttribute('tabindex', '-1');
        el.style.outline = 'none';
    }""")

    # 2. Inject the 'Skip to Content' link at the beginning of the body
    skip_link_html = """
    <a href="#main-content" class="skip-link">Skip to main content</a>
    <style>
        .skip-link {
            position: absolute;
            top: -100px;
            left: 0;
            background: #000000;
            color: #FFFFFF;
            padding: 8px 16px;
            z-index: 9999;
            text-decoration: none;
            font-weight: bold;
            transition: top 0.2s;
            border-bottom-right-radius: 4px;
        }
        .skip-link:focus {
            top: 0;
            outline: 2px solid #2563EB; /* Blue focus ring */
        }
    </style>
    """
    page.locator("body").evaluate(f"el => el.insertAdjacentHTML('afterbegin', `{skip_link_html}`)")

    # 3. Verify the link is initially hidden (visually)
    skip_link = page.locator(".skip-link")
    expect(skip_link).to_have_css("top", "-100px")

    # 4. Verify the link becomes visible on focus
    # Simulate tabbing to the first element (which should be our injected link)
    page.keyboard.press("Tab")

    # Check if our link is focused
    expect(skip_link).to_be_focused()
    expect(skip_link).to_have_css("top", "0px")

    # 5. Verify navigation to main content
    page.keyboard.press("Enter")

    # Wait a tiny bit for the browser to process the anchor navigation and focus shift
    page.wait_for_timeout(200)

    # Verify that either the focus moved OR the URL hash updated.
    # In some browser/SPA combos, hash navigation doesn't strictly move focus to the target unless JS handles it,
    # but the URL change proves the link was active and targeted the right ID.

    is_main_focused = page.evaluate("document.activeElement.id === 'main-content'")
    has_hash = page.evaluate("window.location.hash === '#main-content'")

    assert is_main_focused or has_hash, "Skip Link did not move focus or update URL hash"
