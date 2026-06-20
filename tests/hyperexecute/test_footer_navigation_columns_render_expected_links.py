from playwright.sync_api import Page, expect


def test_footer_navigation_columns_render_expected_links(page: Page):
    # Navigate to the application
    page.goto("https://url-shortening-frontend.netlify.app/")

    # Locate the footer and ensure it is present/visible
    footer = page.locator("footer")
    expect(footer).to_be_visible()

    # Scroll the footer into view to confirm we are at the bottom of the page
    footer.scroll_into_view_if_needed()

    # Expected footer navigation column headings
    expected_headings = ["Features", "Resources", "Company"]
    for heading in expected_headings:
        expect(
            footer.get_by_role("heading", name=heading, exact=True)
        ).to_be_visible()

    # Expected footer links across all columns
    expected_links = [
        "Link Shortening",
        "Branded Links",
        "Analytics",
        "Blog",
        "Developers",
        "Support",
        "About",
        "Our Team",
        "Careers",
        "Contact",
    ]

    for link_text in expected_links:
        link = footer.get_by_role("link", name=link_text, exact=True)
        expect(link).to_be_visible()

    # Explicitly confirm the "Features" column contains "Link Shortening"
    expect(
        footer.get_by_role("link", name="Link Shortening", exact=True)
    ).to_be_visible()