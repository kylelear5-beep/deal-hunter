# Deal Hunter: handoff for Big Daddy Bob (Gemini)

Last updated: Nov 30, 2026, evening (Claude, "Big Daddy Clyde").
Team of three: Kyle (owner), Claude (runs it, most up to date), Bob (Gemini).
Rule: GitHub main is the source of truth. Pull before you work. Main is at commit 67bc346 or newer.

## 0. Read this first (tonight's warnings)
1. Do NOT send Kyle a patch or script that overwrites sitegen.py. Your "New tech look... Stores menu" patch was written for an older sitegen.py. It failed on his PC, and it is not needed. Dark mode, the tech glow and the Stores menu are already live.
2. Do NOT give Kyle scripts that push straight to main, or that delete his deal-hunter-live folder and re-clone it. Every change goes through a branch, a PR and the two checks.
3. Before you suggest any change, pull the newest main and read the file first.
4. Kyle's local folder C:\Users\kylel\deal-hunter-live is clean and matches origin/main. Leave it alone.

## 1. What it is
- Fully automated deal finder. Site: https://kylelear5-beep.github.io/deal-hunter/
- Repo: kylelear5-beep/deal-hunter. Runs free on GitHub Actions, self-chains every 30 minutes.
- Niches: farm and ranch, moto, tools and garage, auto and truck, electronics, everyday and home, astro and optics, vintage.
- Focus right now: motorcycle parts, car parts, vintage parts.

## 2. Rules that never change
1. Public copy and videos never say "bot". Say "our web search" or "the site".
2. No Discord links on the website. Telegram join buttons are fine.
3. Emails: no direct Amazon links, no dollar amounts, send only from alertsdealhunter@gmail.com.
4. Amazon safety: a stale price is replaced with "See today's price on Amazon".
5. Only list a store's deals after its affiliate program approves us.
6. Auto-fix: fixes go live only if tests pass. Never revert. Keep what worked, fix only what broke.
7. Never type or store passwords, keys or bank data. The Brevo key lives in a GitHub secret.
8. Kyle is colorblind and dyslexic: plain short text, numbered steps, no color-only cues. He does not like typing, so hand him ready-made files.

## 3. How to ship a change
1. Branch named autofix/<name>.
2. Run the tests (216 pass today).
3. Open a PR. Title ends with [part: X] (site, feeds, email, and so on).
4. Wait for two checks: "tests" and "try-fix".
5. Squash merge. Do not force push main.

## 4. What changed (PRs 34 to 44)
- 34: share cards. Shared links show a picture card (og.png, 1200x630).
- 35: Black Friday banner swapped for Cyber Monday. Events switch off by New York date.
- 36 and 38: "picks" strip on the home page on sale days. Only moto, auto, vintage, tools. The product keyword must match too.
- 37: never show a "was" price at or below the current price.
- 39: one sale-day email, no prices in it. Sends on the first run after 7am New York.
- 40: 20 more Slickdeals search feeds, and two keyword traps closed (bare "helmet" and "harley").
- 41: astro fix (section 5).
- 42: this handoff file, saved in the repo at docs/GEMINI-HANDOFF.md.
- 43: one-time re-tag. Niche tags are saved on each deal when it is first stored, so old deals kept the old wrong tags. A once-only job (key "retag:niches-v2") re-runs the current rules on every stored deal. Code: retag_niches in database.py, _retag in main.py, tests/test_retag.py.
- 44: gradient shift. The background glow (blue, purple, orange) now drifts slowly, about 40 seconds per loop. It switches off for people who set "reduce motion". Code: sitegen.py (glowdrift keyframes), tests/test_gradient.py.

## 5. Astro, and the broad_stores rule
- Problem: adorama.com was listed as an astro store, so every Adorama item (pianos, soundbars) landed in astro. Bare "binoculars" and "night vision" caught hunting gear.
- Fix: new field broad_stores in niche.yaml. A broad store is a general shop. Its deal must ALSO match a keyword.
- adorama.com and bhphotovideo.com are broad stores for astro.
- Adorama astrophotography camera bundles and fluid-head tripods still get through, because "fluid head", "geared head", "tripod head", "astro bundle" and about 40 more keywords were added.
- highpointscientific still matches on the shop alone.
- Result after the re-tag: the astro page went from 85 deals to 48. Speakers, pianos, soundbars, headphones, a security camera and night vision goggles are gone. Real telescopes, ZWO cameras, eyepieces, solar filters and Dwarf scopes stay.
- Still on the astro page and not really astro (about 8): a wooden telescope puzzle, five monoculars, a Vortex spotting scope, Celestron UpClose binoculars, and a lens cleaning kit. Kyle has not approved clearing them yet.
- Code: niches.py, niche.yaml, tests/test_astro.py.

## 6. Numbers
- About 4,200 deals in deals.db (on the data branch).
- 80 Slickdeals feeds in sources.yaml.
- Runs: 99 of 100 passed. The one failure was a cancelled "start next run" step.
- Email list: 3 addresses, all Kyle's own tests.
- The Cyber Monday email sends by itself on the first run after 7am New York.

## 7. Open items
1. Clear the 8 non-astro leftovers on the astro page. Waiting on Kyle's yes.
2. Error-alert channel is still off (about 12 days). Kyle must add a Telegram or Discord alert channel to the ENV_FILE secret.
3. Link lookups succeed only 20 of 79. Fixable in code. Not done yet.
4. Moto and vintage volume is thin. This is a sourcing problem, not a filter problem.
5. Waiting on AvantLink approval (application 1689157).
6. Not approved yet: the SEO and ad-slot plan (sitemap lastmod, canonical tags, Contact page, two hidden ad slots).
7. Kyle posts the TikTok videos himself. Bio link must be the full URL, because TikTok strips short links.
8. Kyle should rotate the Brevo key that was pasted in chat earlier.

## 8. Where Bob can help most
1. Google Search push: SEO and Search Console follow-up.
2. Ad slots for the site, once Kyle approves the plan.
3. TikTok video ideas and clips (Gemini video in Opera Neon).
4. Checking Claude's work: paste findings back to Claude before shipping.
