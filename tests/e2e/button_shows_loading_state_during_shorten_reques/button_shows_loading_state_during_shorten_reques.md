---
mode: testing
max_steps: 15
timeout: 120
target: chrome
headless: true
---

# Session: button_shows_loading_state_during_shorten_reques

## Step 1
Start at https://url-shortening-frontend.netlify.app/. Type "https://example.com" into the input with placeholder "Shorten a link here..." and click "Shorten It!". Immediately verify the button text changes to "Loading..." and the button becomes disabled while the request is in flight. Do not browse elsewhere.
