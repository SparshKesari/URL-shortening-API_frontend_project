import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="8f406242-cc6f-42c6-a47a-dd34e6ab10cd",
    name="Verify Hero Section on URL Shortening Site",
    tc_id="TC-120",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"hero_heading_text": "More than just shorter links", "get_started_button_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='5b10af65-5707-4fd8-ac01-21aebf730033'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Confirming the hero section is in view', instruction_id='9ccde72a-b514-476d-803c-14d84ab315a5'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: exact text of the large hero heading in the top section (main headline above the Get Started button); role=text', instruction_id='fb3a7500-d914-4eb9-9e44-2db9f3440672'):
        set_var('hero_heading_text', await testmu.vision_query(page, "PRIMARY: exact text of the large hero heading in the top section (main headline above the Get Started button); role=text", ""))
    
    async with testmu.step('Assertion check', instruction_id='d851a770-5396-4514-b5d0-6bb6e412c103'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Hero section heading text is More than just shorter links', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'More than just shorter links', 'extracted_value': '{{hero_heading_text}}', 'store_key': 'hero_heading_text', 'variable_refs': {'{{hero_heading_text}}': 'More than just shorter links'}}], 'sub_checks': [{'description': 'Hero section heading text is More than just shorter links', 'store_key': 'hero_heading_text', 'expected_value': 'More than just shorter links', 'extracted_value': '{{hero_heading_text}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the hero section displays the heading "More than just shorter links"'})
    
    async with testmu.step('PRIMARY: is a button labeled "Get Started" visible on the page right now (in the top hero section)? Answer true or false; role=button; text="Get Started"', instruction_id='9a732576-b0e4-45fc-aa5a-b01eadca3915'):
        set_var('get_started_button_visible', await testmu.vision_query(page, "PRIMARY: is a button labeled \"Get Started\" visible on the page right now (in the top hero section)? Answer true or false; role=button; text=\"Get Started\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='f81e7878-7563-4c35-80cb-ad20ddf18466'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'A button labeled Get Started is visible', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{get_started_button_visible}}', 'store_key': 'get_started_button_visible', 'variable_refs': {'{{get_started_button_visible}}': 'true'}}], 'sub_checks': [{'description': 'A button labeled Get Started is visible', 'store_key': 'get_started_button_visible', 'expected_value': 'true', 'extracted_value': '{{get_started_button_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify a button labeled "Get Started" is visible'})
    
    async with testmu.step('PRIMARY: the hero section’s main headline about “shorter links” is visible | HINTS: large bold text near the top-left of the page Always answer true/false, nothing else.', instruction_id='5b5d639d-7be5-4105-b249-8ce024a5f8f2'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the hero section\u2019s main headline about \u201cshorter links\u201d is visible | HINTS: large bold text near the top-left of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='8afd8a83-23b6-4950-9f4c-4ce1419f0712'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the hero section displays the heading "More than just shorter links" and a button labeled "Get Started" is visible. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)