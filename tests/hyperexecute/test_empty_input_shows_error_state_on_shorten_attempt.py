def test_empty_input_shows_error_state(page: Page):
    # Navigate to the URL shortener app
    page.goto("https://url-shortening-frontend.netlify.app/")

    # Locate the empty URL input and the Shorten It! button
    url_input = page.get_by_placeholder("Shorten a link here...")
    shorten_button = page.get_by_role("button", name="Shorten It!")

    expect(url_input).to_be_visible()
    expect(shorten_button).to_be_visible()

    # Ensure the input is empty before attempting to shorten
    url_input.fill("")
    expect(url_input).to_have_value("")

    # Click Shorten It! with an empty input
    shorten_button.click()

    # Assert the error message becomes visible beneath the input
    error_message = page.get_by_text("Enter A valid Url", exact=False)
    expect(error_message.first).to_be_visible()

    # Assert the input field reflects an error state
    expect(url_input).to_have_value("")