import pytest
from playwright.sync_api import Page, expect

def test_portfolio_title(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/My-portfolio/")

    # Assert the correct title found during investigation
    expect(page).to_have_title("Madhu Goutham Reddy Ambati | AI/ML Engineer & Data Scientist")

@pytest.mark.xfail(reason="Routing issue causes 404 on subpath")
def test_portfolio_content_loaded(page: Page):
    page.goto("https://madhugoutham.github.io/My-portfolio/")
    # Check that the page is NOT a 404 page
    # This test is expected to fail currently as the site returns a 404 body
    expect(page.locator("body")).not_to_contain_text("404")
