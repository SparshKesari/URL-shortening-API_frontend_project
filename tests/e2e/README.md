# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `submitting_an_empty_url_shows_validation_error_s/` — Submitting an empty URL shows validation error state
- `button_shows_loading_state_during_shorten_reques/` — Button shows Loading state during shorten request

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
