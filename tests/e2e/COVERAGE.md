# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **14** → kept after filtering: **14** (dropped 0)
- Verified live & committed: **6** · discarded 1 · failed 7
- Verify rate: **42.9%**

## Functional surface coverage

- Discovered interactive elements: **24**
- Exercised by a verified test: **18** (**75.0%**)

**Not yet covered:** Features, Pricing, Resources, Login, Sign Up, Company

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| URL shortening | 2 | 0 |
| URL shortening validation | 2 | 1 |
| URL shortening loading state | 1 | 1 |
| URL history persistence | 1 | 0 |
| Copy shortened link | 1 | 0 |
| URL history ordering | 1 | 0 |
| Keyboard submission | 1 | 0 |
| Landing hero | 1 | 1 |
| Statistics feature section | 1 | 1 |
| Boost CTA | 1 | 1 |
| Footer navigation | 1 | 1 |
| Header navigation | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 4 | 1 |
| MEDIUM | 5 | 1 |
| LOW | 5 | 4 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 9 | 4 |
| NEGATIVE | 2 | 1 |
| EDGE | 3 | 1 |

**Coverage gaps (no scenario of this type yet):**
- Boost CTA: missing NEGATIVE, EDGE
- Copy shortened link: missing NEGATIVE, EDGE
- Footer navigation: missing NEGATIVE, EDGE
- Header navigation: missing NEGATIVE, EDGE
- Keyboard submission: missing NEGATIVE, EDGE
- Landing hero: missing NEGATIVE, EDGE
- Statistics feature section: missing NEGATIVE, EDGE
- URL history ordering: missing NEGATIVE
- URL history persistence: missing NEGATIVE, EDGE
- URL shortening: missing NEGATIVE
- URL shortening loading state: missing NEGATIVE
- URL shortening validation: missing EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a valid URL produces a result row with copy button | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Type "https://www.google.com" into the input wit |
| SC-003 · Invalid URL string surfaces invalid Url error | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Type "not-a-valid-url" into the input with place |
| SC-005 · Shortened links persist across page reload | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Shorten "https://github.com" via the input with  |
| SC-006 · Copy button changes label to Copied! after click | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Shorten "https://stackoverflow.com" via the inpu |
| SC-007 · Multiple shortened links stack newest-first | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Shorten "https://aaa.com" then shorten "https:// |
| SC-008 · Submit shorten via Enter key | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Click the input with placeholder "Shorten a link |
| SC-014 · Shorten a URL containing special characters and query string | failed | error: Command '['kane-cli', 'run', 'Start at https://url-shortening-frontend.netlify.app/. Type "https://example.com/path?q=hello%20world&x |
| SC-013 · Header navigation links are present | discarded | intent drift — objective involves ['authenticate', 'register'] but Kane performed ['update']: 'verified header navigation links on url-short |

## Run timing

Total: **48.3s** — P1 3.8s, P2 0.0s, P3 0.0s, P4 44.5s, P5 0.0s
