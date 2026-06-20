import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="e0acd805-2d6b-4026-a435-59192d0f38e1",
    name="Verify Statistics Section Headings",
    tc_id="TC-112",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"advanced_statistics_and_feature_card_headings_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='2bf4730e-a380-40e7-bd45-fc439514de9e'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Scrolling down to the Advanced Statistics feature cards', instruction_id='2e73c399-376b-4f77-8cf7-74334d682946'):
        await page.wait_for_load_state('domcontentloaded', timeout=5000)
        await page.evaluate('window.scrollBy(0, 550)')
    
    async with testmu.step('Scrolling up to reveal the Advanced Statistics heading', instruction_id='16e671a2-8ef0-40b0-9804-a2ebe52c59d0'):
        await page.wait_for_load_state('domcontentloaded', timeout=5000)
        await page.evaluate('window.scrollBy(0, -500)')
    
    async with testmu.step('PRIMARY: Are all of these texts visible at the same time on the page: the section heading "Advanced Statistics" and the three feature card headings "Brand Recognition", "Detailed Records", and "Fully Customizable"? Answer true or false.', instruction_id='81a9655b-fe93-4eb4-95d5-2c22ba527f55'):
        set_var('advanced_statistics_and_feature_card_headings_visible', await testmu.vision_query(page, "PRIMARY: Are all of these texts visible at the same time on the page: the section heading \"Advanced Statistics\" and the three feature card headings \"Brand Recognition\", \"Detailed Records\", and \"Fully Customizable\"? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='97a3d939-9668-47c5-97c1-38d45b9adad0'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page shows the heading Advanced Statistics and the feature card headings Brand Recognition, Detailed Records, and Fully Customizable (all visible)', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{advanced_statistics_and_feature_card_headings_visible}}', 'store_key': 'advanced_statistics_and_feature_card_headings_visible', 'variable_refs': {'{{advanced_statistics_and_feature_card_headings_visible}}': 'true'}}], 'sub_checks': [{'description': 'Page shows the heading Advanced Statistics and the feature card headings Brand Recognition, Detailed Records, and Fully Customizable (all visible)', 'store_key': 'advanced_statistics_and_feature_card_headings_visible', 'expected_value': 'true', 'extracted_value': '{{advanced_statistics_and_feature_card_headings_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the heading Advanced Statistics is visible along with three feature card headings Brand Recognition, Detailed Records, and Fully Customizable'})
    
    async with testmu.step('PRIMARY: the feature card heading "Brand Recognition" is visible | HINTS: top section of the page above the footer Always answer true/false, nothing else.', instruction_id='571744dd-8be4-4703-915e-4c2b23de6689'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the feature card heading \"Brand Recognition\" is visible | HINTS: top section of the page above the footer Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='211b3eb9-af01-47e7-95ef-280574bbdae2'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Scroll to the statistics section and verify the heading "Advanced Statistics" is visible along with three feature card headings "Brand Recognition", "Detailed Records", and "Fully Customizable". Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)