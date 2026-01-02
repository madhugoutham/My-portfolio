import pytest
from playwright.sync_api import Page, expect

def test_portfolio_title(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Assert the correct title found during investigation
    expect(page).to_have_title("Madhu Goutham Reddy Ambati | AI/ML Engineer & Data Scientist")

def test_portfolio_content_loaded(page: Page):
    page.goto("https://madhugoutham.github.io/")
    # Check that the page is NOT a 404 page
    expect(page.locator("body")).not_to_contain_text("404")

def test_images_have_alt_text(page: Page):
    """
    UX/Accessibility Check: Ensure all images have alt text.
    Images without alt text are inaccessible to screen reader users.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for the page to be stable
    page.wait_for_load_state("networkidle")

    images = page.locator("img").all()

    missing_alt = []
    for i, img in enumerate(images):
        alt = img.get_attribute("alt")
        # Check if alt attribute is missing (None)
        if alt is None:
             src = img.get_attribute("src") or "unknown"
             missing_alt.append(f"Image {i} src={src}")

    if missing_alt:
        pytest.fail(f"Found images without alt attribute: {missing_alt}")
