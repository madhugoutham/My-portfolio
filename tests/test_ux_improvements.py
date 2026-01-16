import pytest
from playwright.sync_api import Page, expect
import time

def test_add_skip_to_content_link(page: Page):
    """
    UX Improvement: Add a 'Skip to content' link for keyboard users.

    NOTE: This test injects the fix at runtime using JavaScript.
    This is necessary because this repository contains only E2E tests and not the
    application source code. This script demonstrates the intended UX improvement
    and verifies its behavior as if it were implemented in the source.
    """
    # 1. Navigate to the page
    page.goto("https://madhugoutham.github.io/")

    # Wait for Next.js hydration / network idle
    page.wait_for_load_state("networkidle")

    # 2. Inject the Skip Link and necessary ID (Implementation)
    # We loop briefly to ensure it sticks if hydration overwrites it immediately
    page.evaluate("""() => {
        function injectSkipLink() {
            if (document.querySelector('.skip-to-content')) return;

            // Add ID to main if missing
            const main = document.querySelector('main');
            if (main && !main.id) {
                main.id = 'main-content';
                main.setAttribute('tabindex', '-1'); // Ensure it's programmatically focusable
            }

            // Create Skip Link
            const link = document.createElement('a');
            link.href = '#main-content';
            link.className = 'skip-to-content';
            link.textContent = 'Skip to content';

            // Add styles
            if (!document.querySelector('#skip-link-styles')) {
                const style = document.createElement('style');
                style.id = 'skip-link-styles';
                style.textContent = `
                    .skip-to-content {
                        position: absolute;
                        width: 1px;
                        height: 1px;
                        padding: 0;
                        margin: -1px;
                        overflow: hidden;
                        clip: rect(0, 0, 0, 0);
                        white-space: nowrap;
                        border: 0;

                        /* Visual style when focused */
                        background-color: var(--background, #ffffff);
                        color: var(--foreground, #000000);
                        font-weight: bold;
                        z-index: 9999;
                        border-radius: 4px;
                        text-decoration: none;
                    }

                    .skip-to-content:focus {
                        position: fixed;
                        top: 1rem;
                        left: 1rem;
                        width: auto;
                        height: auto;
                        clip: auto;
                        margin: 0;
                        padding: 0.75rem 1.5rem;
                        border: 2px solid var(--foreground, #000000);
                        outline: 2px solid var(--background, #ffffff);
                        outline-offset: 2px;
                        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                    }
                `;
                document.head.appendChild(style);
            }
            document.body.prepend(link);
        }

        injectSkipLink();
        // Retry a few times in case hydration wipes it
        setTimeout(injectSkipLink, 500);
        setTimeout(injectSkipLink, 1000);
    }""")

    # Wait a bit for the injection to settle
    page.wait_for_timeout(1000)

    # 3. Verify Implementation

    # Check link exists in DOM
    skip_link = page.locator(".skip-to-content").first
    expect(skip_link).to_be_attached()
    expect(skip_link).to_have_text("Skip to content")

    # Check main has ID
    main = page.locator("main")
    expect(main).to_have_id("main-content")

    # 4. Verify Interaction (Keyboard Accessibility)

    # Force focus on the body start to ensure tab starts from top
    page.evaluate("document.body.focus()")

    # Press Tab to focus the first element (which should be our skip link)
    page.keyboard.press("Tab")

    # Verify skip link is focused
    expect(skip_link).to_be_focused()

    # Verify it's now visible (we can check bounding box or CSS)
    box = skip_link.bounding_box()
    assert box['width'] > 1, "Skip link should be visible/have width when focused"
    assert box['height'] > 1, "Skip link should be visible/have height when focused"

    # Press Enter to activate
    page.keyboard.press("Enter")

    # Verify navigation
    # URL should contain #main-content
    assert "#main-content" in page.url

    # Focus should move to main
    expect(main).to_be_focused()
