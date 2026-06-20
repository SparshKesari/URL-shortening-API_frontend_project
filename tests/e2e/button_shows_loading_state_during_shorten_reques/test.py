import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="c18dfa95-da2c-4373-a412-d370fdeec6c5",
    name="Web || sparshktestmuai || TC-106",
    tc_id="TC-106",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"shorten_button_text_loading": "Loading...", "shorten_button_disabled_in_flight": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='d2b97ac6-6899-4b83-9070-e0570b543fd2'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Typing https://example.com into the shortener input', instruction_id='d755b06e-539a-4410-b0d8-115b42a2ce5b'):
        element_0 = page.locator("internal:role=textbox[name=\"Enter A Valid Url\"i]")
        
        await element_0.click()
        await element_0.fill("https://example.com")
    
    async with testmu.step('Clicking the "Shorten It!" button', instruction_id='782f2aef-569e-477d-bdaf-95b8b44db35d'):
        _loc_1 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_1.click()
    
    async with testmu.step("PRIMARY: exact text displayed on the URL shortener submit button in the purple input bar (the button on the right side of the 'Shorten a link here...' textbox)", instruction_id='391879ae-a73d-4f2d-901a-d64f591e782c'):
        set_var('shorten_button_text_loading', await testmu.vision_query(page, "PRIMARY: exact text displayed on the URL shortener submit button in the purple input bar (the button on the right side of the 'Shorten a link here...' textbox)", ""))
    
    async with testmu.step('PRIMARY: disabled/enabled state of the URL shortener submit button; role=button; text="Loading..." | HINTS: right side of the purple URL input bar', instruction_id='bfddc832-d4f8-44d7-82a5-d0076afe3cdb'):
        await page.wait_for_load_state('domcontentloaded', timeout=5000)
        set_var('shorten_button_disabled_in_flight', await testmu.textual_query(page, "PRIMARY: disabled/enabled state of the URL shortener submit button; role=button; text=\"Loading...\" | HINTS: right side of the purple URL input bar", ""))
    
    async with testmu.step('Assertion check', instruction_id='3360e695-aa6d-4670-8e4c-e58b983fa633'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Shorten It! button text is Loading...', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'Loading...', 'extracted_value': '{{shorten_button_text_loading}}', 'store_key': 'shorten_button_text_loading', 'variable_refs': {'{{shorten_button_text_loading}}': 'Loading...'}}, {'description': 'Shorten It! button is disabled while the request is in flight', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{shorten_button_disabled_in_flight}}', 'store_key': 'shorten_button_disabled_in_flight', 'variable_refs': {'{{shorten_button_disabled_in_flight}}': 'true'}}], 'sub_checks': [{'description': 'Shorten It! button text is Loading...', 'store_key': 'shorten_button_text_loading', 'expected_value': 'Loading...', 'extracted_value': '{{shorten_button_text_loading}}', 'operator': 'equals', 'transforms': ['strip']}, {'description': 'Shorten It! button is disabled while the request is in flight', 'store_key': 'shorten_button_disabled_in_flight', 'expected_value': 'true', 'extracted_value': '{{shorten_button_disabled_in_flight}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Immediately verify the button text changes to "Loading..." and the button becomes disabled while the request is in flight.'})
    
    async with testmu.step('PRIMARY: the link-shortening button shows “Loading...” | HINTS: right side of the link input bar Always answer true/false, nothing else.', instruction_id='b7726a15-8c6c-4f4b-9b18-d23e79f39335'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the link-shortening button shows \u201cLoading...\u201d | HINTS: right side of the link input bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='71b4b58f-c557-42fb-a671-e1d97a2dfe6d'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "https://example.com" into the input with placeholder "Shorten a link here..." and click "Shorten It!". Immediately verify the button text changes to "Loading..." and the button becomes disabled while the request is in flight. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)