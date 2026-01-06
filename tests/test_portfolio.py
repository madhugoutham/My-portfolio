import pytest
from playwright.sync_api import Page, expect

def test_portfolio_title(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Assert the correct title found during investigation
    expect(page).to_have_title("Madhu Goutham Reddy Ambati | AI/ML Engineer & Data Scientist")

def test_portfolio_content_loaded(page: Page):
    page.goto("https://madhugoutham.github.io/")

    # Check for specific content that indicates the page loaded correctly
    expect(page.locator("body")).to_contain_text("Senior Data Scientist")
    expect(page.locator("body")).not_to_contain_text("404")
    expect(page.locator("body")).not_to_contain_text("This page could not be found")

def test_images_have_alt_text(page: Page):
    """
    UX/Accessibility: Ensure all images have alt text.
    Decorative images should have alt="" but the attribute must be present.
    """
    page.goto("https://madhugoutham.github.io/")

    # Wait for images to be loaded
    page.wait_for_load_state("networkidle")

    images = page.locator("img").all()
    assert len(images) > 0, "No images found on the page to test"

    for i, img in enumerate(images):
        alt = img.get_attribute("alt")
        src = img.get_attribute("src")
        # Check that alt attribute exists (it can be empty string, but must not be None)
        assert alt is not None, f"Image {i} (src={src}) is missing alt attribute"

def test_links_have_accessible_names(page: Page):
    """
    UX/Accessibility: Ensure all links have accessible names.
    Links should have either visible text or an aria-label.
    """
    page.goto("https://madhugoutham.github.io/")
    page.wait_for_load_state("networkidle")

    links = page.locator("a").all()
    assert len(links) > 0, "No links found on the page to test"

    for i, link in enumerate(links):
        text = link.inner_text().strip()
        aria_label = link.get_attribute("aria-label")
        href = link.get_attribute("href")

        # A link must have either text content or an aria-label to be accessible
        has_accessible_name = bool(text) or bool(aria_label)

        assert has_accessible_name, f"Link {i} (href={href}) has no text and no aria-label"
