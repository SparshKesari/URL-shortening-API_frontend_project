import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="e86ca253-0251-40bb-8c47-37854768af79",
    name="Web || sparshktestmuai || TC-123",
    tc_id="TC-123",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='db0b02cc-c343-4734-adb5-9cf634237968'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Clicking the "Shorten It!" button with empty input', instruction_id='8f0f7582-9b0e-411e-af23-c16dd5b5f4c6'):
        _loc_1 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Navigate refresh', instruction_id='91d3fbc0-b346-441d-8bf1-3cbc31af4cfe'):
        await page.reload()
    
    async with testmu.step('Clicking the "Shorten It!" button with empty input', instruction_id='0427ee97-301e-444f-8121-7c733c21c79e'):
        _loc_2 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Waiting briefly after submitting empty form', instruction_id='455c8caa-ba2f-42bc-b88c-29f27f20b4ce'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: an error message is shown under the "Shorten a link here..." input field | HINTS: below the input in the link-shortener bar Always answer true/false, nothing else.', instruction_id='3083d690-c0e3-42bf-986c-fbbc54867474'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an error message is shown under the \"Shorten a link here...\" input field | HINTS: below the input in the link-shortener bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='fb92c7e9-ae76-45e2-b504-80804811ab14'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Leave the input with placeholder "Shorten a link here..." empty and click the "Shorten It!" button. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)