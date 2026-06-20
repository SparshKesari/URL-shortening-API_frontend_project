# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **13** → kept after filtering: **12** (dropped 1)
- Verified live & committed: **1** · discarded 0 · failed 1
- Verify rate: **8.3%**

## Functional surface coverage

- Discovered interactive elements: **24**
- Exercised by a verified test: **2** (**8.3%**)

**Not yet covered:** Shorten It!, Advanced Statistics, Brand Recognition, Detailed Records, Fully Customizable, Boost your links today, Features, Pricing, Resources, Login, Sign Up, Link Shortening, Branded Links, Analytics, Blog, Developers, Support, Company, About, Our Team

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| URL shortening input validation | 3 | 0 |
| URL shortening | 1 | 0 |
| URL shortening keyboard submit | 1 | 0 |
| Copy shortened link | 1 | 0 |
| Persistence of shortened links | 1 | 0 |
| URL shortening list ordering | 1 | 0 |
| Responsive navigation menu | 1 | 0 |
| Hero / landing content | 1 | 1 |
| Feature cards section | 1 | 0 |
| Boost CTA section | 1 | 0 |
| Footer navigation | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 4 | 0 |
| MEDIUM | 5 | 0 |
| LOW | 4 | 1 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 8 | 1 |
| NEGATIVE | 2 | 0 |
| EDGE | 3 | 0 |

**Coverage gaps (no scenario of this type yet):**
- Boost CTA section: missing NEGATIVE, EDGE
- Copy shortened link: missing NEGATIVE, EDGE
- Feature cards section: missing NEGATIVE, EDGE
- Footer navigation: missing NEGATIVE, EDGE
- Hero / landing content: missing NEGATIVE, EDGE
- Persistence of shortened links: missing NEGATIVE
- Responsive navigation menu: missing NEGATIVE, EDGE
- URL shortening: missing NEGATIVE, EDGE
- URL shortening keyboard submit: missing NEGATIVE, EDGE
- URL shortening list ordering: missing NEGATIVE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-013 · Whitespace-only input is treated as empty and shows error | failed | error: Command '['kane-cli', 'run', 'Navigate to https://url-shortening-frontend.netlify.app/. Type a single space character into the input  |

## Run timing

Total: **46.1s** — P1 3.6s, P2 0.0s, P3 0.0s, P4 42.5s, P5 0.0s
