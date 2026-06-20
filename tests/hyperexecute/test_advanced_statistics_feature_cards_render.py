def test_advanced_statistics_feature_cards_render(page):
    page.goto("https://url-shortening-frontend.netlify.app/")
    page.wait_for_load_state("domcontentloaded")

    # Section heading
    advanced_statistics = page.get_by_role("heading", name="Advanced Statistics")
    advanced_statistics.scroll_into_view_if_needed()
    expect(advanced_statistics).to_be_visible()

    # Feature card headings
    brand_recognition = page.get_by_role("heading", name="Brand Recognition")
    detailed_records = page.get_by_role("heading", name="Detailed Records")
    fully_customizable = page.get_by_role("heading", name="Fully Customizable")

    brand_recognition.scroll_into_view_if_needed()

    expect(brand_recognition).to_be_visible()
    expect(detailed_records).to_be_visible()
    expect(fully_customizable).to_be_visible()