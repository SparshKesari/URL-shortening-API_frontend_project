import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="4188b6c6-70a1-44bd-a700-d97a57127f68",
    name="Web || sparshktestmuai || TC-113",
    tc_id="TC-113",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"cta_heading_and_button_visible": "true", "__cp_final": "true"},
    default_action_timeout_ms=10000,
    default_navigation_timeout_ms=30000,
    kane_run_v4=True,
)

async def _resolve_ranked_locator(page, locators, description=""):
    """Return the first locator in *locators* that matches at least one element.

    Mirrors Selenium's ranked-selector iteration: tries each locator in the
    order supplied and stops at the first match, preserving selector rank
    priority rather than DOM order (which .or_().first would use).

    When no locator resolves:
      - description provided (V3 path): returns ``testmu.locator(page,
        description=description)`` — a VisionLocator that triggers the heal
        cascade when its action method is awaited.
      - description omitted (V4 path): raises ``TimeoutError``.
    """
    for _loc in locators:
        if await _loc.count() > 0:
            return _loc
    if description:
        import testmu
        return testmu.locator(page, description=description)
    raise TimeoutError("ranked locator resolution exhausted — no selector matched")


@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='4a9d9d77-8bc4-453a-a3ec-06ff69eafd7c'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Confirming we are at the bottom CTA section', instruction_id='8322208e-23dc-4cc6-a582-94d4294d4bb7'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: Is the bottom CTA section visible showing the heading text "Boost your links today" and a "Get Started" button beneath it? Answer true or false only. | HINTS: center area above the dark footer', instruction_id='0d6afad6-2c2e-4101-8ee6-7b0e5c82dce4'):
        set_var('cta_heading_and_button_visible', await testmu.vision_query(page, "PRIMARY: Is the bottom CTA section visible showing the heading text \"Boost your links today\" and a \"Get Started\" button beneath it? Answer true or false only. | HINTS: center area above the dark footer", ""))
    
    async with testmu.step('Assertion check', instruction_id='18ae19c8-5b9d-4277-b626-d0321ae73917'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Bottom CTA section shows heading Boost your links today and a Get Started button beneath it', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{cta_heading_and_button_visible}}', 'store_key': 'cta_heading_and_button_visible', 'variable_refs': {'{{cta_heading_and_button_visible}}': 'true'}}], 'sub_checks': [{'description': 'Bottom CTA section shows heading Boost your links today and a Get Started button beneath it', 'store_key': 'cta_heading_and_button_visible', 'expected_value': 'true', 'extracted_value': '{{cta_heading_and_button_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the heading Boost your links today is visible with a Get Started button beneath it in the bottom CTA section'})
    
    async with testmu.step('PRIMARY: the heading "Boost your links today" is visible | HINTS: center of the bottom call-to-action section above the footer Always answer true/false, nothing else.', instruction_id='213faefb-5bc7-43fd-bda0-76b7f4542a44'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the heading \"Boost your links today\" is visible | HINTS: center of the bottom call-to-action section above the footer Always answer true/false, nothing else.", ""))


if __name__ == "__main__":
    testmu.run(test)