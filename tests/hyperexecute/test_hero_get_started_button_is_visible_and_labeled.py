import re
from playwright.sync_api import Page, expect


def test_hero_get_started_button_visible_and_labeled(page: Page):
    page.goto("https://url-shortening-frontend.netlify.app/")

    # Verify the hero heading is visible
    hero_heading = page.get_by_role(
        "heading", name=re.compile(r"More than just shorter links", re.IGNORECASE)
    )
    expect(hero_heading).to_be_visible()

    # Locate the Get Started button in the hero section
    get_started_button = page.get_by_role(
        "button", name=re.compile(r"Get Started", re.IGNORECASE)
    )
    if get_started_button.count() == 0:
        get_started_button = page.get_by_role(
            "link", name=re.compile(r"Get Started", re.IGNORECASE)
        )

    hero_get_started = get_started_button.first

    # Assert it is visible, enabled, and correctly labeled
    expect(hero_get_started).to_be_visible()
    expect(hero_get_started).to_be_enabled()
    expect(hero_get_started).to_have_text(re.compile(r"Get Started", re.IGNORECASE))