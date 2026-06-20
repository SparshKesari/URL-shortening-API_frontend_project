import re
from playwright.sync_api import Page, expect


def test_hero_section_displays_headline_and_get_started_button(page: Page):
    # Navigate to the URL shortening site
    page.goto("https://url-shortening-frontend.netlify.app/", wait_until="domcontentloaded")

    # Assert the hero headline is visible with the expected text
    hero_heading = page.get_by_role(
        "heading", name="More than just shorter links"
    )
    expect(hero_heading).to_be_visible()
    expect(hero_heading).to_have_text(re.compile(r"\s*More than just shorter links\s*"))

    # Assert the "Get Started" button is visible
    get_started_button = page.get_by_role("button", name="Get Started").first
    expect(get_started_button).to_be_visible()
    expect(get_started_button).to_be_enabled()