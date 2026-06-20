import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="fc9c953f-f2f4-49d5-9a7c-2dea115b7145",
    name="Web || sparshktestmuai || TC-122",
    tc_id="TC-122",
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='23c79945-54f4-424f-a6a6-00645e217d0b'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Typing the URL into the shortener input field', instruction_id='51549e99-0581-4258-b07c-2832d99c2678'):
        element_0 = page.locator("internal:role=textbox[name=\"Enter A Valid Url\"i]")
        
        await element_0.click()
        await element_0.fill("https://www.example.com")
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('PRIMARY: wait for the link shortener submit button to change from "Loading..." to "Shorten It!" and become clickable', instruction_id='7bff4fbf-1d5e-4c84-8eeb-c64b65a7134b'):
            await page.wait_for_timeout(1000)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the button labeled "Shorten It!" is visible (not "Loading...")'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    
    async with testmu.step('Clicking the Shorten It! button', instruction_id='36c5e9a6-789c-4d6b-a414-e88907847ed5'):
        _loc_1 = page.locator("internal:role=button[name=\"Shorten It!\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: the "Shorten It!" button is visible | HINTS: right side of the link-shortening input bar Always answer true/false, nothing else.', instruction_id='80357f71-3ff5-44a3-9c61-d6690e189eb3'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Shorten It!\" button is visible | HINTS: right side of the link-shortening input bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='36cd5c67-5345-4c21-8652-1f2ea1919ed7'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "https://www.example.com" into the input with placeholder "Shorten a link here..." and click "Shorten It!". Immediately observe the button. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)