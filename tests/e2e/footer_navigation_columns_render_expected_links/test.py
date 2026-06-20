import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="bb5008ab-c053-45c5-9c24-bfd23a48d373",
    name="Web || sparshktestmuai || TC-117",
    tc_id="TC-117",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"footer_contains_all_specified_links": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://url-shortening-frontend.netlify.app/', instruction_id='baec98c8-5352-4ffb-808b-7f7fe4cbbc92'):
        await page.goto("https://url-shortening-frontend.netlify.app/")
    
    async with testmu.step('Confirming we are at the page footer', instruction_id='d68b3b0b-e9e8-4ba2-ad4b-393d54caef11'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: is the dark footer at the bottom showing the link texts "Link Shortening", "Branded Links", "Analytics", "Blog", "Developers", "Support", "About", "Our Team", "Careers", and "Contact" all visible? Answer true or false.', instruction_id='c97783f5-5216-4fef-b8b5-a0d0079cf493'):
        set_var('footer_contains_all_specified_links', await testmu.vision_query(page, "PRIMARY: is the dark footer at the bottom showing the link texts \"Link Shortening\", \"Branded Links\", \"Analytics\", \"Blog\", \"Developers\", \"Support\", \"About\", \"Our Team\", \"Careers\", and \"Contact\" all visible? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='63f36647-985e-4fd3-b159-ffbe4ae335e5'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Footer contains link texts: Link Shortening, Branded Links, Analytics, Blog, Developers, Support, About, Our Team, Careers, Contact', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{footer_contains_all_specified_links}}', 'store_key': 'footer_contains_all_specified_links', 'variable_refs': {'{{footer_contains_all_specified_links}}': 'true'}}], 'sub_checks': [{'description': 'Footer contains link texts: Link Shortening, Branded Links, Analytics, Blog, Developers, Support, About, Our Team, Careers, Contact', 'store_key': 'footer_contains_all_specified_links', 'expected_value': 'true', 'extracted_value': '{{footer_contains_all_specified_links}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the footer contains the link texts Link Shortening, Branded Links, Analytics, Blog, Developers, Support, About, Our Team, Careers, and Contact.'})
    
    async with testmu.step('PRIMARY: the page footer shows a “Features” links column with “Link Shortening” visible | HINTS: bottom section of the page Always answer true/false, nothing else.', instruction_id='667fe098-fac4-4ba0-9c8d-ed42158234e1'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the page footer shows a \u201cFeatures\u201d links column with \u201cLink Shortening\u201d visible | HINTS: bottom section of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='ea4ec5f7-c424-4062-bf72-76800b903b5b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Scroll to the footer and verify it contains the link texts "Link Shortening", "Branded Links", "Analytics", "Blog", "Developers", "Support", "About", "Our Team", "Careers", and "Contact". Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)