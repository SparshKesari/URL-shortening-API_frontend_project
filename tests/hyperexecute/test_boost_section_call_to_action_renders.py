from playwright.sync_api import Page, expect


def test_boost_section_cta_renders(page: Page):
    page.goto("https://url-shortening-frontend.netlify.app/")

    # Locate the bottom CTA section by its heading text
    cta_heading = page.get_by_role("heading", name="Boost your links today")
    cta_heading.scroll_into_view_if_needed()
    expect(cta_heading).to_be_visible()
    expect(cta_heading).to_have_text("Boost your links today")

    # Locate the "Get Started" button beneath the heading
    get_started_button = page.get_by_role("button", name="Get Started").or_(
        page.get_by_role("link", name="Get Started")
    ).last
    expect(get_started_button).to_be_visible()
    expect(get_started_button).to_be_enabled()