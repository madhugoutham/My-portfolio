import pytest
import os
from playwright.sync_api import Page, expect

def test_accessible_section_headings(page: Page):
    """
    Test that demonstrates fixing the accessibility issue where section headers
    are just <p> tags with class 'section-label'.

    This test injects 'patches/fix_headings.js' and verifies the fix.
    """
    # Navigate to the portfolio website
    page.goto("https://madhugoutham.github.io/")

    # Wait for the section labels to be present to ensure content is loaded
    page.wait_for_selector(".section-label")

    # Read the patch file
    # Assuming test is in tests/ directory and patches is in root
    patch_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "patches/fix_headings.js")

    with open(patch_path, "r") as f:
        patch_code = f.read()

    # Inject the fix
    page.evaluate(patch_code)

    # Verify the fix
    labels = page.locator(".section-label").all()
    assert len(labels) > 0, "No section labels found"

    for label in labels:
        expect(label).to_have_attribute("role", "heading")
        expect(label).to_have_attribute("aria-level", "2")
