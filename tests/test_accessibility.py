import pytest
from playwright.sync_api import Page, expect

def test_images_have_alt_text(page: Page):
    """
    UX/A11y: Ensure all images have alt attributes for screen readers.
    This includes decorative images which should have empty alt="" but must have the attribute.
    """
    page.goto("https://madhugoutham.github.io/")

    # Select all image elements
    images = page.locator("img").all()

    for i, img in enumerate(images):
        # We can't easily check for attribute existence with expect() in a loop without custom logic
        # So we assert that the attribute value is not None.
        alt_text = img.get_attribute("alt")
        assert alt_text is not None, f"Image {i} (src={img.get_attribute('src')}) is missing alt attribute"

def test_buttons_have_accessible_names(page: Page):
    """
    UX/A11y: Ensure all buttons have an accessible name.
    Name calculation:
    1. aria-label
    2. aria-labelledby (we just check presence here for simplicity)
    3. visible text content
    4. alt text of child image
    """
    page.goto("https://madhugoutham.github.io/")

    buttons = page.locator("button").all()

    for i, btn in enumerate(buttons):
        # 1. Check aria-label
        aria_label = btn.get_attribute("aria-label")
        if aria_label:
            continue

        # 2. Check aria-labelledby
        aria_labelledby = btn.get_attribute("aria-labelledby")
        if aria_labelledby:
            continue

        # 3. Check visible text
        text = btn.inner_text().strip()
        if text:
            continue

        # 4. Check for child image with alt text
        # This is a simplified check.
        images_with_alt = btn.locator("img[alt]").count()
        if images_with_alt > 0:
            # Check that at least one image has non-empty alt or we accept that it has an alt attribute?
            # Usually if it's the only content, it needs non-empty alt.
            # Let's check if any image has non-empty alt.
            has_img_alt = False
            for j in range(images_with_alt):
                alt = btn.locator("img[alt]").nth(j).get_attribute("alt")
                if alt:
                    has_img_alt = True
                    break
            if has_img_alt:
                continue

        # If we reach here, the button has no accessible name
        pytest.fail(f"Button {i} (class={btn.get_attribute('class')}) has no accessible name (no aria-label, aria-labelledby, text, or img alt)")

def test_social_links_have_labels(page: Page):
    """
    UX/A11y: Social media links (icon only) must have aria-labels.
    """
    page.goto("https://madhugoutham.github.io/")

    # These classes are specific to the implementation observed
    social_links = page.locator("a.social-icon").all()

    for i, link in enumerate(social_links):
        aria_label = link.get_attribute("aria-label")
        href = link.get_attribute("href")
        assert aria_label, f"Social link to {href} is missing aria-label"

def test_external_links_security(page: Page):
    """
    UX/Security: External links opening in new tab must have rel="noopener noreferrer".
    """
    page.goto("https://madhugoutham.github.io/")

    # Find all links with target="_blank"
    external_links = page.locator("a[target='_blank']").all()

    for i, link in enumerate(external_links):
        rel = link.get_attribute("rel")
        href = link.get_attribute("href")
        # Check that rel contains both noopener and noreferrer
        assert rel and "noopener" in rel and "noreferrer" in rel, \
            f"External link to {href} missing safe rel attributes (found: {rel})"
