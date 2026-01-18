import pytest
from playwright.sync_api import Page, expect

def test_portfolio_title(page: Page):
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Assert the correct title found during investigation
    expect(page).to_have_title("Madhu Goutham Reddy Ambati | AI/ML Engineer & Data Scientist")

def test_portfolio_content_loaded(page: Page):
    page.goto("https://madhugoutham.github.io/")

    # Check that key content is visible
    expect(page.locator("h1")).to_contain_text("I reduce fraud losses")
    expect(page.locator("h2").first).to_contain_text("Madhu Goutham Reddy Ambati")
