import pytest
from playwright.sync_api import Page, expect
import time

def test_skip_to_content_improvement(page: Page):
    """
    UX Improvement Demonstration: Skip to Content Link

    NOTE: This repository contains only end-to-end tests for the live website
    (https://madhugoutham.github.io/). We do not have access to the application
    source code. Therefore, this test demonstrates the proposed UX improvement
    by injecting the necessary HTML/CSS/JS at runtime.

    Improvement:
    - Adds a "Skip to content" link as the first element of the body.
    - Ensures the link is visible on focus.
    - Adds an ID to the main content area to ensure the link works.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for hydration/rendering to stabilize
    page.wait_for_load_state("networkidle")
    page.locator("main").wait_for(state="visible")

    # --- INJECTION START ---
    page.evaluate("""
        () => {
            console.log("Injecting Skip Link...");
            // 1. Ensure the main content has an ID to link to
            const main = document.querySelector('main');
            if (main) {
                if (!main.id) {
                    main.id = 'main-content';
                }
                // Add tabindex="-1" to make it programmatically focusable
                main.setAttribute('tabindex', '-1');
            } else {
                console.error("Main tag not found!");
            }

            // 2. Create the skip link
            const skipLink = document.createElement('a');
            skipLink.href = '#main-content';
            skipLink.className = 'skip-link';
            skipLink.innerText = 'Skip to content';
            skipLink.tabIndex = 0; // Explicitly ensure it's in tab order

            // 3. Add styles for the skip link
            const style = document.createElement('style');
            style.textContent = `
                .skip-link {
                    position: absolute;
                    top: -40px;
                    left: 0;
                    background: #000;
                    color: white;
                    padding: 8px;
                    z-index: 9999;
                    transition: top 0.1s;
                    text-decoration: none;
                    font-weight: bold;
                    font-family: sans-serif;
                }
                .skip-link:focus {
                    top: 0;
                }
            `;

            document.head.appendChild(style);
            // Insert as the VERY FIRST element of body
            document.body.prepend(skipLink);
        }
    """)
    # --- INJECTION END ---

    # --- VERIFICATION ---

    # Check if the element exists immediately after injection
    count = page.locator(".skip-link").count()
    if count == 0:
        pytest.fail("Skip link was injected but not found. Hydration might have wiped it.")

    # Focus logic: Reset focus
    page.evaluate("if (document.activeElement) document.activeElement.blur()")

    # Press Tab
    page.keyboard.press("Tab")

    # Check if the skip link is focused
    skip_link = page.locator(".skip-link")
    expect(skip_link).to_be_focused()
    expect(skip_link).to_be_visible()

    # Press Enter to activate the link
    page.keyboard.press("Enter")

    # Verify focus moved to main content
    is_main_focused = page.evaluate("document.activeElement.id === 'main-content'")
    focused_id = page.evaluate("document.activeElement.id")

    assert is_main_focused, f"Focus did not move to #main-content. Currently focused: {focused_id}"
