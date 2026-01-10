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

def test_images_have_alt_attribute(page: Page):
    """
    UX/Accessibility Test: Verify that all images on the page have an alt attribute.
    Note: The alt attribute can be empty (alt="") for decorative images, but it must be present.
    Missing alt attribute causes screen readers to read the filename, which is bad UX.
    """
    page.goto("https://madhugoutham.github.io/")
    page.wait_for_load_state("networkidle")

    images = page.locator("img").all()

    # Sanity check: ensure we are actually testing something
    assert len(images) > 0, "No images found on the page to test."

    for i, image in enumerate(images):
        alt_text = image.get_attribute("alt")
        # Assert alt attribute exists (None means missing)
        assert alt_text is not None, f"Image {i} (src={image.get_attribute('src')}) is missing alt attribute."

def test_resume_link_is_visible(page: Page):
    """
    UX Test: Ensure the Resume link is visible and has a valid href.
    This is a primary call-to-action on the portfolio.
    """
    page.goto("https://madhugoutham.github.io/")

    # Locate the resume link.
    resume_link = page.get_by_role("link", name="Resume")

    expect(resume_link).to_be_visible()

    href = resume_link.get_attribute("href")
    assert href, "Resume link is missing href attribute"
    # Basic validation that it points to a file or location
    assert len(href) > 0, "Resume link href is empty"

def test_schedule_call_link_is_visible(page: Page):
    """
    UX Test: Ensure the 'Schedule a Call' link is visible and functional.
    This is a critical conversion point for the portfolio.
    """
    page.goto("https://madhugoutham.github.io/")

    # Locate the schedule call link.
    # Using text locator as it might be a button styled as a link or vice versa
    schedule_link = page.get_by_role("link", name="Schedule a Call")

    expect(schedule_link).to_be_visible()

    href = schedule_link.get_attribute("href")
    assert href, "Schedule a Call link is missing href attribute"
    assert len(href) > 0, "Schedule a Call link href is empty"
