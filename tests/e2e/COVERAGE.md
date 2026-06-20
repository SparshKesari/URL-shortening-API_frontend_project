# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **14** → kept after filtering: **12** (dropped 2)
- Verified live & committed: **2** · discarded 0 · failed 10
- Verify rate: **16.7%**

## Functional surface coverage

- Discovered interactive elements: **24**
- Exercised by a verified test: **1** (**4.2%**)

**Not yet covered:** Get Started, More than just shorter links, Advanced Statistics, Brand Recognition, Detailed Records, Fully Customizable, Boost your links today, Features, Pricing, Resources, Login, Sign Up, Link Shortening, Branded Links, Analytics, Blog, Developers, Support, Company, About

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| URL shortening validation | 2 | 1 |
| URL shortening | 1 | 0 |
| URL shortening loading state | 1 | 1 |
| Copy shortened link | 1 | 0 |
| Result persistence | 1 | 0 |
| Result list ordering | 1 | 0 |
| Responsive navigation menu | 1 | 0 |
| Hero call to action | 1 | 0 |
| Feature cards section | 1 | 0 |
| Boost call to action | 1 | 0 |
| Footer navigation | 1 | 0 |
| Keyboard submit | 1 | 0 |
| Page metadata | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 3 | 1 |
| MEDIUM | 6 | 1 |
| LOW | 5 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 8 | 0 |
| NEGATIVE | 2 | 1 |
| EDGE | 4 | 1 |

**Coverage gaps (no scenario of this type yet):**
- Boost call to action: missing NEGATIVE, EDGE
- Copy shortened link: missing NEGATIVE, EDGE
- Feature cards section: missing NEGATIVE, EDGE
- Footer navigation: missing NEGATIVE, EDGE
- Hero call to action: missing NEGATIVE, EDGE
- Keyboard submit: missing NEGATIVE
- Page metadata: missing NEGATIVE, EDGE
- Responsive navigation menu: missing NEGATIVE, EDGE
- Result list ordering: missing NEGATIVE
- Result persistence: missing NEGATIVE
- URL shortening: missing NEGATIVE, EDGE
- URL shortening loading state: missing NEGATIVE
- URL shortening validation: missing EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a valid URL produces a result row with copy button | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Type "https://www.google.com" into the input wit |
| SC-003 · Submitting an invalid URL surfaces an invalid Url message | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Multiple shortened links accumulate with newest first | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Shorten "https://www.one.com" via the input and  |
| SC-008 · Mobile menu toggle reveals navigation links | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-013 · Submitting URL via Enter key after focusing input | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-009 · Hero Get Started button is visible and labeled correctly | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-010 · Advanced Statistics feature cards render with correct titles | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-011 · Boost section displays heading and Get Started button | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-012 · Footer shows all navigation column links | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-014 · Page title reflects the Shortify branding | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **44.6s** — P1 4.3s, P2 0.0s, P3 0.0s, P4 40.3s, P5 0.0s
