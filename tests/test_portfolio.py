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
    # This test is expected to fail currently as the site returns a 404 body
    expect(page.locator("body")).not_to_contain_text("404")

def test_images_have_alt_text(page: Page):
    page.goto("https://madhugoutham.github.io/")
    page.wait_for_load_state("networkidle")

    # Get all image elements
    images = page.locator("img").all()

    # Check each image for the presence of an alt attribute
    for i, image in enumerate(images):
        alt_text = image.get_attribute("alt")
        # Start with a more basic check: alt attribute must exist
        assert alt_text is not None, f"Image {i} is missing the 'alt' attribute"
        # We allow empty alt text (alt="") as it is valid for decorative images
