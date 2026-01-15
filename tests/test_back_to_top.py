import pytest
from playwright.sync_api import Page, expect

def test_add_back_to_top_button(page: Page):
    """
    UX Improvement: Add a "Back to Top" button that appears when scrolling down.

    This test injects the necessary CSS and JS to implement the feature and then verifies:
    1. The button exists in the DOM.
    2. It is initially hidden.
    3. It appears after scrolling.
    4. Clicking it scrolls the page to the top.
    5. It is accessible (aria-label).
    """

    # 1. Navigate to the page
    page.goto("https://madhugoutham.github.io/")

    # Wait for the page to be stable before injecting
    page.wait_for_load_state("networkidle")

    # 2. Inject CSS
    # Using specific classes to match the site's theme if possible,
    # but defining custom styles for reliability.
    # We use a high z-index to ensure visibility.
    css = """
    .back-to-top {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        padding: 0.75rem;
        background-color: #2563eb; /* blue-600 */
        color: white;
        border-radius: 9999px; /* rounded-full */
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        cursor: pointer;
        opacity: 0;
        visibility: hidden;
        transition: all 0.3s ease-in-out;
        z-index: 50;
        border: none;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .back-to-top.visible {
        opacity: 1;
        visibility: visible;
        transform: translateY(0);
    }

    .back-to-top:hover {
        transform: scale(1.1);
        background-color: #1d4ed8; /* blue-700 */
    }

    /* Ensure it doesn't overlap with other fixed elements if any */
    @media (max-width: 768px) {
        .back-to-top {
            bottom: 1.5rem;
            right: 1.5rem;
        }
    }
    """

    page.add_style_tag(content=css)

    # 3. Inject JS to create button and logic
    js = """
    (() => {
        // Create button
        const btn = document.createElement('button');
        btn.className = 'back-to-top';
        btn.setAttribute('aria-label', 'Back to top');
        btn.innerHTML = `
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 15l-6-6-6 6"/>
            </svg>
        `;
        document.body.appendChild(btn);

        // Scroll logic
        const toggleVisibility = () => {
            if (window.scrollY > 300) {
                btn.classList.add('visible');
            } else {
                btn.classList.remove('visible');
            }
        };

        window.addEventListener('scroll', toggleVisibility);

        // Click logic
        btn.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });

        // Initial check
        toggleVisibility();
    })();
    """

    page.evaluate(js)

    # 4. Verify Implementation

    btn = page.locator(".back-to-top")

    # Verify accessibility
    expect(btn).to_have_attribute("aria-label", "Back to top")

    # Verify initially hidden (since we are at top)
    # Note: opacity 0 or visibility hidden doesn't mean "hidden" in playwright strict sense (detached),
    # but expect(btn).not_to_be_visible() checks specific CSS properties including visibility.
    expect(btn).not_to_be_visible()

    # Scroll down to trigger visibility
    page.evaluate("window.scrollTo(0, 500)")

    # Verify visible
    expect(btn).to_be_visible()

    # Click to scroll back up
    btn.click()

    # Verify scroll position returns to roughly 0 (allow for some float/smooth scroll delay)
    # We wait for a condition since smooth scroll takes time
    page.wait_for_function("window.scrollY < 10")

    # Verify hidden again
    expect(btn).not_to_be_visible()
