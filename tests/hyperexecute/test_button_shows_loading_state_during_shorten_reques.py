from playwright.sync_api import Page, expect


def test_button_shows_loading_state_during_shorten_request(page: Page):
    page.goto("https://url-shortening-frontend.netlify.app/")

    url_input = page.get_by_role("textbox", name="Enter A Valid Url")
    expect(url_input).to_be_visible()
    url_input.click()
    url_input.fill("https://example.com")

    shorten_button = page.get_by_role("button", name="Shorten It!")
    expect(shorten_button).to_be_enabled()

    # Capture the loading-state button as soon as the request kicks off.
    loading_button = page.get_by_role("button", name="Loading...")

    shorten_button.click()

    # Button text changes to "Loading..." while the request is in flight.
    expect(loading_button).to_be_visible(timeout=5000)
    expect(loading_button).to_have_text("Loading...")

    # Button is disabled while the request is in flight.
    expect(loading_button).to_be_disabled()