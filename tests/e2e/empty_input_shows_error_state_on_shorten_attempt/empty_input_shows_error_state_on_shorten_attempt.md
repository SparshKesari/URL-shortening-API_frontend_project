---
mode: testing
max_steps: 15
timeout: 120
target: chrome
headless: true
---

# Session: empty_input_shows_error_state_on_shorten_attempt

## Step 1
Start at https://url-shortening-frontend.netlify.app/. Leave the input with placeholder "Shorten a link here..." empty and click the "Shorten It!" button. Verify the searchbar enters its error state (the error message "Enter A valid Url" becomes visible). Do not browse elsewhere.
