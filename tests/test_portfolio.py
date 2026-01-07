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
    UX/A11y Check: Verify that all images have an alt attribute.
    This ensures screen reader users can understand the content of images.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for the main content to load
    page.wait_for_selector("img")

    images = page.locator("img").all()
    assert len(images) > 0, "No images found on the page to test"

    for i, img in enumerate(images):
        alt = img.get_attribute("alt")
        # Fail if alt attribute is missing (None). Empty string ("") is acceptable for decorative images.
        assert alt is not None, f"Image {i} (src={img.get_attribute('src')}) is missing alt attribute"

def test_links_have_accessible_names(page: Page):
    """
    UX/A11y Check: Verify that all links have accessible names.
    A link must have either visible text content OR an aria-label.
    """
    page.goto("https://madhugoutham.github.io/")

    links = page.locator("a").all()

    for i, link in enumerate(links):
        text = link.text_content().strip()
        aria_label = link.get_attribute("aria-label")
        href = link.get_attribute("href")

        # Check if the link has accessible name
        has_accessible_name = bool(text) or bool(aria_label)

        assert has_accessible_name, f"Link {i} (href={href}) has no visible text and no aria-label"
