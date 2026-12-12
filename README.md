# SarniaSites design references

The library the build routine (and Toby and Tom) read before designing a client draft. Everything here is for reference only: borrow the technique, never the content, wording, logos, photos or drawings of another site.

**The one rule (Dec 2026): be proportionate.** Good small-business sites feel human because every visible element is tied to a fact about the business, and they are calm enough that a visitor knows what to do in five seconds. Over-built is as much slop as generic. Start with `guides/proportionate-design.md`.

```
guides/proportionate-design.md   READ FIRST: size tiers, hero rules, spacing, motion budget, the five tests
guides/reference-teardowns.md    upclimbing.gg and the SarniaSites Ridgeline Roofing hero, taken apart
guides/content-triage.md         what to take from a Facebook pack, photos, page count, copy
guides/local-functional.md       opening hours, maps, contact, JSON-LD (code included)
guides/fonts-and-colour-shortlist.md   fonts and palettes chosen from the brand
industries/                      one brief per business type (trades, shop, food, beauty, charity, professional, venues)
routine/                         the current build routine prompt, and the previous one for rollback
research/                        the sourced report and raw notes behind the rules (small-business-anti-slop-report.md)
00-our-best-work/                craft bar: sarnia.site, World Aid Walk, Pure Reflections, Datum (ambitious; not the default)
heroes/                          ~35 hero screenshots in 14 archetypes (now for tier L only)
anti-examples/                   what generic trade sites look like
guides/ (older)                  typography, colour, branding, motion, trade playbook, slop tells, house fingerprint
tools/slop-lint.mjs              Playwright check for measurable AI-template tells
```

## How the routine uses it (in order)

1. `guides/proportionate-design.md`, then `guides/reference-teardowns.md`.
2. The matching `industries/<type>.md`, then `guides/content-triage.md`.
3. `guides/fonts-and-colour-shortlist.md` and `guides/local-functional.md`.
4. Only for a tier L business with a strong unusual asset: `heroes/README.md` and the older guides.
5. Build, then run the slop lint:
   ```bash
   python3 -m http.server 8080 &   # from the site folder
   node /tmp/benchmarks/design-references/tools/slop-lint.mjs http://localhost:8080/ --avoid-fonts "Fraunces,Bricolage Grotesque"
   ```
   Fix every FAIL; look at every WARN.

## Adding references

Save desktop screenshots at 1280 to 1440px wide as JPEG (quality about 82) into the right `heroes/` folder, named `site-name-what-to-notice.jpg`, and add a line to `heroes/README.md`. Prefer small local businesses and trades over SaaS. Still to do: screenshots (390px and desktop) of upclimbing.gg, the Ridgeline build and the industry exemplar sites listed in `industries/README.md`.

## Tools
- tools/slop-lint.mjs: scans a served site for AI-slop tells.
- tools/type-check.py: measures rendered type sizes, line counts, overflow, small text and duplicate buttons at 390, 768 and 1440 (Playwright, Python). Run it on every page before finishing.
