import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="69b5bbca-028a-4c9b-9a78-4ba5c277d9d2",
    name="Web || sparshktestmuai || TC-103",
    tc_id="TC-103",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"error_message_enter_a_valid_url_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='e2e6082a-c9dd-46f9-991d-1a746ce5790c'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Clicking the Shorten It! button with an empty input', instruction_id='9272305c-775f-43d2-aecc-024cfa2dc5d1'):
        _loc_1 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Navigate refresh', instruction_id='39164ae9-9866-45fb-9c7b-8ec0396ac81c'):
        await page.reload()
    
    async with testmu.step('Clicking the "Shorten It!" button with empty input', instruction_id='b3256fee-155c-4024-95d5-53f57faf5184'):
        _loc_2 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('PRIMARY: Is the error message "Enter A valid Url" visible below the URL input field (the input with placeholder "Shorten a link here...")? Answer true or false.', instruction_id='11866cf1-7256-4f8d-abf2-860701fdcf85'):
        set_var('error_message_enter_a_valid_url_visible', await testmu.vision_query(page, "PRIMARY: Is the error message \"Enter A valid Url\" visible below the URL input field (the input with placeholder \"Shorten a link here...\")? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='0eb98ee6-7cd4-4fb9-80f6-6e6d0d1f6f9b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Error message "Enter A valid Url" is visible in the searchbar error state', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{error_message_enter_a_valid_url_visible}}', 'store_key': 'error_message_enter_a_valid_url_visible', 'variable_refs': {'{{error_message_enter_a_valid_url_visible}}': 'true'}}], 'sub_checks': [{'description': 'Error message "Enter A valid Url" is visible in the searchbar error state', 'store_key': 'error_message_enter_a_valid_url_visible', 'expected_value': 'true', 'extracted_value': '{{error_message_enter_a_valid_url_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the searchbar enters its error state (the error message "Enter A valid Url" becomes visible).'})
    
    async with testmu.step('PRIMARY: the error message "Enter A valid Url" is visible beneath the link input field | HINTS: below the "Shorten a link here..." search bar Always answer true/false, nothing else.', instruction_id='de28a150-db79-48cb-8de8-b2548ae87633'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the error message \"Enter A valid Url\" is visible beneath the link input field | HINTS: below the \"Shorten a link here...\" search bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='453c08e4-70b6-48a8-9a71-3cff6563ce36'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Leave the input with placeholder "Shorten a link here..." empty and click the "Shorten It!" button. Verify the searchbar enters its error state (the error message "Enter A valid Url" becomes visible). Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)