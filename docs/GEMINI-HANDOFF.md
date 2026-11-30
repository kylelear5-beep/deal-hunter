# Deal Hunter: handoff for Big Daddy Bob (Gemini)

Last updated: Nov 30, 2026 (Claude, "Big Daddy Clyde").
Team of three: Kyle (owner), Claude (runs it, most up to date), Bob (Gemini).
Rule: GitHub main is the source of truth. Pull before you work.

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
2. Run the tests (212 pass today).
3. Open a PR. Title ends with [part: X] (site, feeds, email, and so on).
4. Wait for two checks: "tests" and "try-fix".
5. Squash merge. Do not force push main.

## 4. What changed this week (PRs 34 to 41)
- 34: share cards. Shared links show a picture card (og.png, 1200x630).
- 35: Black Friday banner swapped for Cyber Monday. Events switch off by New York date.
- 36 and 38: "picks" strip on the home page on sale days. Only moto, auto, vintage, tools. The product keyword must match too.
- 37: never show a "was" price at or below the current price.
- 39: one sale-day email, no prices in it. Sends on the first run after 7am New York.
- 40: 20 more Slickdeals search feeds, and two keyword traps closed (bare "helmet" and "harley").
- 41: astro fix. Astro went from 29 deals to 2 real telescopes. Details in section 5.

## 5. Astro, and the new broad_stores rule
- Problem: adorama.com was listed as an astro store, so every Adorama item (pianos, soundbars) landed in astro. Bare "binoculars" and "night vision" caught hunting gear.
- Fix: new field broad_stores in niche.yaml. A broad store is a general shop. Its deal must ALSO match a keyword.
- adorama.com and bhphotovideo.com are now broad stores for astro.
- Kyle confirmed Adorama does sell astrophotography camera bundles and tripods with fluid heads for telescopes. These still get through, because "fluid head", "geared head", "tripod head", "astro bundle" and 40 more keywords are added.
- highpointscientific still matches on the shop alone.
- Code: niches.py (Niche.broad_stores, _host_in), niche.yaml, tests/test_astro.py.

## 6. Numbers
- 4,222 deals in deals.db (on the data branch).
- 80 Slickdeals feeds in sources.yaml.
- Runs: 99 of 100 passed. The one failure was a cancelled "start next run" step.
- Email list: 3 addresses, all Kyle's own tests.

## 7. Open items
1. Error-alert channel is still off. Kyle must add a Telegram or Discord alert channel to the ENV_FILE secret.
2. Link lookups succeed only 20 of 79. Fixable in code. Not done yet.
3. Moto and vintage volume is thin. This is a sourcing problem, not a filter problem.
4. Waiting on AvantLink approval (application 1689157).
5. Not approved yet: the SEO and ad-slot plan (sitemap lastmod, canonical tags, Contact page, two hidden ad slots).
6. Kyle posts the TikTok videos himself. Bio link must be the full URL, because TikTok strips short links.
7. Kyle should rotate the Brevo key that was pasted in chat earlier.

## 8. Where Bob can help most
1. Google Search push: SEO and Search Console follow-up.
2. Ad slots for the site, once Kyle approves the plan.
3. TikTok video ideas and clips (Gemini video in Opera Neon).
4. Checking Claude's work: paste findings back to Claude before shipping.
