# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `empty_input_shows_error_state_on_shorten_attempt/` — Empty input shows error state on shorten attempt
- `button_shows_loading_state_during_shorten_reques/` — Button shows Loading state during shorten request
- `hero_get_started_button_is_visible_and_labeled/` — Hero Get Started button is visible and labeled
- `advanced_statistics_feature_cards_render/` — Advanced Statistics feature cards render
- `boost_section_call_to_action_renders/` — Boost section call-to-action renders
- `footer_navigation_columns_render_expected_links/` — Footer navigation columns render expected links

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
