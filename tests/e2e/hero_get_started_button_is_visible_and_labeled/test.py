import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="22a2721b-36ee-43c0-8b9c-e871cd663860",
    name="Verify Hero Section Elements",
    tc_id="TC-111",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"hero_heading_more_than_just_shorter_links_visible": "true", "get_started_button_present_and_clickable": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='b1d10ea2-512b-4bc4-86df-fed7f5bc4c66'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Confirming the hero section is located', instruction_id='610b68c5-ebdb-4edd-a399-58335d17cbd3'):
        await page.wait_for_timeout(100)
    
    async with testmu.step('Confirming the hero section is located', instruction_id='50835d26-9677-4f4e-a4c5-2940f1c516c0'):
        await page.wait_for_timeout(100)
    
    async with testmu.step('Pausing briefly to confirm hero heading and button', instruction_id='0552bcbb-96e5-4c5c-a060-56e9dbc811ee'):
        await page.wait_for_timeout(100)
    
    async with testmu.step('Stabilizing page before verifying hero heading and button', instruction_id='3a8b212a-1010-469a-b234-932d24bd794a'):
        await page.wait_for_timeout(100)
    
    async with testmu.step('PRIMARY: is the hero section heading "More than just shorter links" visible on the page right now (in the large hero headline area)? Answer true or false.', instruction_id='5694fd1c-1607-4e33-824c-eac03f679eae'):
        set_var('hero_heading_more_than_just_shorter_links_visible', await testmu.vision_query(page, "PRIMARY: is the hero section heading \"More than just shorter links\" visible on the page right now (in the large hero headline area)? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='2eccbe0e-ec54-4370-aad6-4c9dd7c129be'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Hero section heading "More than just shorter links" is visible', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{hero_heading_more_than_just_shorter_links_visible}}', 'store_key': 'hero_heading_more_than_just_shorter_links_visible', 'variable_refs': {'{{hero_heading_more_than_just_shorter_links_visible}}': 'true'}}], 'sub_checks': [{'description': 'Hero section heading "More than just shorter links" is visible', 'store_key': 'hero_heading_more_than_just_shorter_links_visible', 'expected_value': 'true', 'extracted_value': '{{hero_heading_more_than_just_shorter_links_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the hero section heading "More than just shorter links" is visible'})
    
    async with testmu.step('PRIMARY: Determine if there is a visible "Get Started" button in the hero section and whether it is enabled/clickable (not disabled). Answer true or false. | HINTS: the teal button below the hero headline "More than just shorter links"', instruction_id='c99dba5e-b04d-4378-8bcb-f7a5dc5f1f70'):
        await page.wait_for_load_state('domcontentloaded', timeout=5000)
        set_var('get_started_button_present_and_clickable', await testmu.textual_query(page, "PRIMARY: Determine if there is a visible \"Get Started\" button in the hero section and whether it is enabled/clickable (not disabled). Answer true or false. | HINTS: the teal button below the hero headline \"More than just shorter links\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='e6d1ed4d-8d71-4234-96d9-687529550029'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': '"Get Started" button is present and enabled/clickable', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{get_started_button_present_and_clickable}}', 'store_key': 'get_started_button_present_and_clickable', 'variable_refs': {'{{get_started_button_present_and_clickable}}': 'true'}}], 'sub_checks': [{'description': '"Get Started" button is present and enabled/clickable', 'store_key': 'get_started_button_present_and_clickable', 'expected_value': 'true', 'extracted_value': '{{get_started_button_present_and_clickable}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify a "Get Started" button is present and clickable within the page'})
    
    async with testmu.step('PRIMARY: the hero heading “More than just shorter links” is visible | HINTS: top-left of the main hero section Always answer true/false, nothing else.', instruction_id='34394de5-32a6-43cc-b81c-0f183affedb6'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the hero heading \u201cMore than just shorter links\u201d is visible | HINTS: top-left of the main hero section Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='996c5e5d-6ebe-4e7d-9e9a-dadc5f9cf7e9'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the hero section heading "More than just shorter links" is visible and a "Get Started" button is present and clickable within the page. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)