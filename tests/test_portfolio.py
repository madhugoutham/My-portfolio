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
    expect(page.locator("body")).not_to_contain_text("This page could not be found")

def test_images_have_alt_text(page: Page):
    """
    UX/Accessibility Check: All images must have an alt attribute.
    Decorative images should have alt="" but the attribute must exist.
    """
    page.goto("https://madhugoutham.github.io/")

    images = page.locator("img").all()
    # Ensure there is at least one image to test (sanity check)
    assert len(images) > 0, "No images found on the page to test"

    for i, img in enumerate(images):
        # We use evaluate to check for the existence of the attribute,
        # because get_attribute returns None if missing.
        has_alt = img.evaluate("el => el.hasAttribute('alt')")
        assert has_alt, f"Image at index {i} (src={img.get_attribute('src')}) is missing the 'alt' attribute"

def test_links_have_accessible_names(page: Page):
    """
    UX/Accessibility Check: All links must have an accessible name.
    This can be provided by:
    1. Visible text content
    2. An 'aria-label' attribute
    3. An image inside the link with an 'alt' attribute
    """
    page.goto("https://madhugoutham.github.io/")

    links = page.locator("a").all()
    assert len(links) > 0, "No links found on the page to test"

    for i, link in enumerate(links):
        text = link.text_content().strip()
        aria_label = link.get_attribute("aria-label")

        # Check for child image with alt text
        has_img_with_alt = False
        images = link.locator("img").all()
        for img in images:
            if img.evaluate("el => el.hasAttribute('alt')") and img.get_attribute("alt"):
                has_img_with_alt = True
                break

        # A link is accessible if it has text OR an aria-label OR an image with alt text
        is_accessible = bool(text) or bool(aria_label) or has_img_with_alt

        href = link.get_attribute("href")
        assert is_accessible, f"Link at index {i} (href={href}) has no accessible name (no text, aria-label, or child image with alt)"
