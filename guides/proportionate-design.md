# Proportionate design: the rule that sits above every other guide

> **Dial update 2 (Dec 2026):** builds were calm but all alike and the headlines were too big (104 to 118px). Now: tailor every build (different nav, type, section layouts and rhythm from the last five; hero stays text over a full-bleed photo), bring back studio craft and a few considered motion moments, and keep h1 at 56 to 88px on desktop. Limits are enforced by tools/type-check.py. See routine/build-routine-prompt.md sections 'Not a template company' and 6.


> **Dial update (Dec 2026):** the calm builds felt too empty. The target is about a third of the way back toward lively, still leaning calm. Allowed again, in proportion to the tier: subtle graphics in the brand's line style (including in the services block, and one or two light accents in the hero), gentle scroll reveals, up to two very subtle ambient loops (tier S one), a reviews section on every site (with clearly marked placeholder cards when there are no real reviews; never invented ones), and a fuller page (about, how it works, areas, closing call to action). Hero layouts may vary (full-bleed photo is the default; split with a trade-shaped crop, type-led, or overlapping panel also fine). Still banned: crowded heroes, stat strips, tickers, stickers, collages, illustrated scenes, filler images and effects for their own sake. Where this note and the sections below disagree, this note wins.


**The failure we keep having is no longer "looks like AI defaults". It is "tries too hard".** A small sandwich shop got a hero with an illustrated scene, floating cards, a ticker, three motifs and a signature animation. Nobody knew where to look or what to tap. That is slop too: unchosen decoration, just more of it.

The research (see `research/small-business-anti-slop-report.md`) agrees on one thing: sites feel human-made when **every visible element is tied to a fact about the business** (a real photo of their work, a colour from their logo, their phone number, their prices and hours) and the page is calm enough that the visitor knows what to do in five seconds.

Labels used below: **[S]** a named human/usability source supports it. **[I]** inference from the two teardowns and the research; treat as a strong default and test it.

## 1. Scale the site to the business

Read the pack, then pick a tier before designing anything. Say which in the design plan.

| Tier | Looks like | Site | Ambition |
|---|---|---|---|
| **S, small** | sandwich shop, dog walker, nail studio, one-person trade, a thin Facebook pack (under ~12 usable photos, few services) | One page. Hero, what we do (or menu), a few photos, hours + map, contact. | Calm and quick. No signature piece. Typography, one good photo and plain copy do the work. |
| **M, medium** | trades with 4 to 8 services, a pet shop, a small salon, a cafe with a real menu | One page, plus a separate page only where a block is longer than about a screen (a gallery, a price list, a full menu). | One restrained touch of character (see section 5). |
| **L, large** | counsellors (services, fees, about, FAQ), a venue with prices and a timetable, a firm with many services and lots of real photos, a charity with events | Multi-page: Home, Services, Gallery/Work, Prices or Fees, About, Contact (only the ones with real content). | Consistent system across pages; the home page still works alone. |

**Multi-page rule (from Toby):** separate pages beat a long anchor-scroll when there is real extra information. The home page must still be useful on its own (what they do, where, the call button, hours, a taste of the work) and link clearly to the other pages. Small businesses with little to say stay on one page. Never pad pages to look bigger. **Whatever the tier, the visitor can call in one tap from every screen.**

## 2. The hero: one photo, one headline, one action

Both reference sites Toby likes (upclimbing.gg and the SarniaSites Ridgeline build) have the same bones: **one real photo, one short headline, at most two buttons, nothing else shouting.** See `reference-teardowns.md`.

Rules:
1. **Background photo by default.** A full-bleed real photo of the actual work, premises, people or product, with the text sitting on it. Not a boxed photo beside the text, not a collage, not an illustration. [I] (both references; NN/g also prefers a single static hero to a carousel [S])
2. **Overlay so text is legible:** a gradient that is light at the top and strong behind the text (upclimbing runs roughly 50% to 20% to 92% ink from top to bottom [S, read from its CSS]). A flat 30% black overlay failed contrast in NN/g's test, 50% passed [S]. Check the text against the lightest part of the photo: 4.5:1 body, 3:1 large text [S, WCAG 1.4.3].
3. **Contents, in order:** headline (3 to 6 words, says what and where, set big), one supporting sentence, a primary button (Call, tap-to-call) and at most one secondary (Get a quote / Book / See the menu). That is the whole hero. [I]
4. **Nothing else in the hero:** no stat strip, no review count, no trust-badge row, no chips, no ticker, no stickers, no scroll cue, no floating cards, no second image. If a licence or insurance line is real and matters (Gas Safe, NICEIC), it goes in one quiet line under the buttons, once. [I]
5. **At most one hand-made accent** in the hero (a drawn underline under a word, or a single drawn line that draws in once). Optional, and only if it is in the brand's own drawing style. [I]
6. **The headline and the primary button must be visible on the first screen at 390 x 844.** upclimbing.gg fails this on mobile (photo and ticker fill the first screen) and it is the one thing not to copy. [S for above-the-fold attention: about 57% of viewing time is above the fold (NN/g); the 390 test is [I]]
7. **No good photo?** Do not force a weak one. Use a flat brand-colour hero with big type and, at most, one simple trade drawing. Never stock photos, never AI-generated people. [S: NN/g found real people get attention and stock people are ignored; people who suspect AI rate images lower even when real]
8. **Height:** about 85 to 100svh on desktop, but never so tall that the next section's top edge is invisible (a visible edge invites scrolling). On mobile let the content decide; do not force 100svh if it pushes the buttons off screen. [I]

The older heroes in `heroes/README.md` (collage, cut-outs, oversized letter, masked photos, illustrated scene, 3D) are for tier L businesses whose strongest asset genuinely calls for it, and they are no longer the default. If in doubt, use the calm full-bleed photo.

## 3. Functional first: "what question does this answer?"

Every section, every image, every graphic must answer a question a customer actually has (What do you do? Where? How much? Are you open? Can I see your work? How do I reach you?). If it only exists "because websites usually have one", cut it.

- **Photos must carry information:** the work, the people, the premises, the product, the van only if it helps recognition. NN/g found users study information-carrying images and ignore decorative ones [S]. A photo used just to fill a gap is a defect. Fewer, better photos beat more (hero 1, gallery 6 to 12, a section photo only where it shows the thing described). [I]
- **Contact details are the product.** Phone, address, opening hours and a short form, always in plain text, accurate and matching their Google profile. Half of consumers are put off by out-of-date contact info (BrightLocal 2019, US) [S] and NN/g says never replace phone and address with a form [S]. See `local-functional.md`.
- **Prices or a price range** wherever the pack has them. Missing prices are a named deterrent. [S: BrightLocal, Whitespark]
- **Never show Facebook-derived vanity numbers** (reviews, followers, "100% recommend"). Keep the existing rule.

## 4. Spacing and layout (calm, not cramped, not vast)

Only partly sourced. Sources conflict on pixel padding, so test at 1440 and 390 and trust your eye. [S/I]

- 4/8px spacing scale. Container about 1200 to 1240px, side gutter `clamp(20px, 5vw, 64px)` (the upclimbing values). [I]
- Body 17 to 18px, line-height 1.5 to 1.65, measure about 65 characters (Butterick: 120 to 145% leading, 45 to 90 characters per line) [S]. Big display text 0.92 to 1.1 leading, slight negative tracking. [I]
- Section padding about `clamp(4rem, 8vw, 7rem)`, **varied** rather than identical; "uniform everything" is a named tell. [S for the tell, I for the numbers]
- Let sections differ in structure only as much as the content differs. A price list is a table. A menu is a list. A service list can be a list. Do not invent a new component per section to avoid "repetition"; repetition of a clean pattern is calm. One grid of identical cards at most.
- Left-align body copy. Alternate a warm off-white and one brand tone for rhythm; avoid pure #000 and #fff grounds (tint toward the brand hue). [S: Refactoring UI says true black looks unnatural]

## 5. Graphics and motion budget

**Graphics.** The default is none beyond the logo and real photos. A tier M or L site may have **one** custom detail drawn in the brand's own line style (a ridge line under a roofer's hero, a pipe line, a drawn underline), used once or twice. No icon-in-a-circle grids, no gradient blobs, no abstract floating shapes, no stock illustration, no emoji, no glow, no glass. [S: these are the named tells] Small trade SVG icons are fine where an icon carries meaning (a service list), in one consistent stroke. An illustrated scene is not a hero.

**Motion.** [S: NN/g: feedback about 100ms, most UI 200 to 300ms, anything over 500ms drags; fades 100 to 400ms, once; avoid on mobile; never animate body copy; no scrolljacking]
1. One easing curve sitewide (upclimbing uses `cubic-bezier(0.22, 1, 0.36, 1)`), with delays and durations varied by element role so it does not read as "everything fades in the same way". [I]
2. **Hero:** the headline, supporting line and buttons rise 12 to 16px and fade in once, staggered, finished inside about a second. Optionally a slow photo drift (Ken Burns) on desktop. [I from both references]
3. **Interaction feedback:** button lift/press, link underline, focus-visible, form states. 100 to 200ms.
4. **Scroll reveals:** optional, only on images and secondary blocks, once, 12px, under 400ms. Not on text paragraphs, not on mobile if it feels slow. [S/I]
5. **Ambient loops:** none, or one single loop that tells the service (and only on tier L). Pause offscreen. [I]
6. No parallax, no scroll-jacking, no marquees/tickers by default, no counters, no cursor effects.
7. `prefers-reduced-motion`: everything off and the page must look finished. [S: Smashing/web standards]

## 6. Type and colour

Choose from `guides/fonts-and-colour-shortlist.md`. Chosen for the brand's personality, not rotated to be different. Two families at most plus an optional script/mono accent. Palette sampled from the logo or hero photo: one dominant, one supporting, one action colour (reserved for Call/Book/links), tinted neutrals. Avoid indigo/purple gradients, dark mode with neon, dark-and-gold (unless it is the logo), and "cream + serif" as a reflex. Contrast 4.5:1 for text.

## 7. Branding

The logo sits in the header at a legible size and is reused in the footer and favicon; if it is small or blurry, redraw faithfully as SVG (existing rule). Colours come from the logo or banner. The business name appears in the hero or header without needing the visitor to hunt for it. Do not describe the logo, the van or the colours in words, and never build a section about them.

## 8. The five tests before you ship

1. **Five-second test:** at 390px, what does the first screen say, and what is the one thing to tap? If you need more than one answer, remove things.
2. **Purpose test:** for each section and image, write the customer question it answers. No question, delete it.
3. **Calm test (squint):** shrink the screenshot. Is there one clear focal point per screen? Are there more than 6 distinct elements in the hero?
4. **Size test:** is this proportionate to the business? Would the owner of a sandwich shop be embarrassed or confused by it?
5. **Phone test:** is there a tap-to-call within one tap on every screen, a working tel: link, hours, and a map or directions link?
