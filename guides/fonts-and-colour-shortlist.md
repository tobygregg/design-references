# Fonts and colour: a shortlist that is chosen, not rotated

Read after `proportionate-design.md`. The point is to choose type and colour **from the business**, not to be different for its own sake. Rotating faces because "the last build used X" produced odd choices; a sturdy, well-set face used again is better than a quirky one that does not fit.

## What is actually known

- Critics name the **recipe**, not one font: Inter everywhere, Space Grotesk/Geist/Instrument Serif combos, a serif-italic accent word in a sans hero, indigo-purple gradients, glow, permanent dark mode, cream background plus serif plus grotesque (Krebs 2026 scan of 1,590 sites; 925 Studios; DesignRush). [S, blog-grade]
- Critics do **not** agree on single fonts (one font blog recommends Space Grotesk and DM Sans as alternatives to Inter, another flags Space Grotesk). Fraunces, Bricolage Grotesque and DM Sans were not named as slop by anything fetched. They stay retired here only because the studio itself has overused them. [S/I]
- Type scale (Butterick): body 15 to 25px on the web, line spacing 120 to 145%, 45 to 90 characters per line, add 5 to 12% letter-spacing to all caps. Utopia: define a small-screen and large-screen scale and interpolate. [S]
- Colour: 4.5:1 for normal text, 3:1 for large text (WCAG 1.4.3). Refactoring UI: 8 to 10 greys and 5 to 10 shades of the primary, accents sparing, start from a very dark grey rather than black. 60/30/10 is a guideline, not a rule. [S]
- Self-host fonts: avoids sending visitor IPs to Google (German court ruling), and web.dev covers `font-display`, subsetting and `size-adjust` fallbacks. [S]

## Choosing a face from the business

1. Look at the logo lettering, signage, van or flyer. Is it heavy and practical, warm and friendly, elegant, outdoorsy, community-minded, or professional? Pick the group below.
2. Choose one display face and one body face. Display-only faces (Anton, Bebas Neue, Staatliches, Italiana, Gilda, Cormorant at small sizes) are never body text.
3. Prefer **static files for 2 to 3 weights**, variable only if you use many weights. Keep to 3 font files, preload the heading file, `font-display: swap`.
4. Self-host woff2 from `@fontsource` (or `@fontsource-variable`), keep the OFL licence. Weights below were checked against the Fontsource npm packages on 2026-12-12 (fonts.google.com was unreachable from the research sandbox), so glance at the live font page before shipping.

## Shortlist by personality (none are on the studio's retired list)

Pairings are judgement, not sourced. `S` = static weights, `V` = variable available.

**Sturdy / trades.** Barlow (and Semi Condensed; S 100-900) with Bitter (V 100-900), Zilla Slab (S 300-700) with Work Sans (V), Roboto Slab (V), Rokkitt (V) with Nunito Sans, Overpass (V, highway-sign feel) with Bitter, Libre Franklin (V) with Zilla Slab, Chivo (V) with Source Serif 4, Saira Condensed (S) with Libre Franklin. Use Barlow Condensed sparingly; it is on the retired display list.

**Friendly / food and shops.** Nunito Sans (V) with DM Serif Display or Rufina, Karla (V) with Lora (V) or Rufina, Alegreya (V) with Alegreya Sans, Quicksand (V) with Lora, Fredoka (V) or Baloo 2 (V) for playful, Caveat (V) for one short hand-written line only.

**Elegant / beauty.** Cormorant Garamond (V 300-700, use large; thin when small) with Jost (V) or Tenor Sans, Marcellus (S 400) with Jost, Bodoni Moda (V) with Jost, Josefin Sans (V) with EB Garamond. Keep Italiana and Gilda Display to big headings only.

**Outdoors / sport / venues.** Big Shoulders Display (V 100-900) with Work Sans or Barlow, Lexend (V) with Bitter, Epilogue (V) with Source Serif 4, Anton or Staatliches for big short headings (S 400 only). upclimbing.gg itself pairs a distressed display face with Rubik for body.

**Charity / community.** Literata (V, opsz) with Albert Sans or Red Hat Text, Source Serif 4 (V) with Nunito Sans, Merriweather (V) with Nunito Sans, Alegreya Sans (S).

**Professional / wellbeing.** Newsreader (V) with Albert Sans, EB Garamond (V) with Work Sans, Libre Baskerville (V) with Libre Franklin, Crimson Pro (V) with Albert Sans, Cabin (V) with Source Serif 4.

**Caution.** Newer grotesques (Onest, Schibsted Grotesk, Albert Sans, Red Hat, Epilogue) are good but could become the next default; use them as the quiet body face, not the thing that defines the brand. Fontshare, Velvetyne and Open Foundry faces were not verified for licence or weights; if you use one, download and self-host it, keep the licence file, and note the source in the README. The pool of ~200 verified faces in `typography.md` is still valid for tier L builds with a strong personality.

## Colour: from the logo or the hero photo

1. Sample the logo file or the hero photo with an eyedropper (do not guess). That is the **brand colour**. A second colour only if the logo has one.
2. **Action colour:** one colour reserved for Call, Book and links so it reads as "tap me" everywhere. If the brand colour is already button-like, use it for that; otherwise pick a clear, different hue from the logo or the photo (upclimbing's orange Book button against lime and teal).
3. **Neutrals:** a warm off-white for backgrounds and a tinted dark for text, tinted toward the brand hue. Not #000, not #fff, not Tailwind's default slate or gray.
4. Check text on every background at 4.5:1. If the brand colour fails as text on white, use a darker shade for text and keep the original for large fills.
5. Avoid: indigo/purple gradients, neon on black, dark-and-gold "premium" unless it is truly the logo, and the cream plus serif plus terracotta reflex.
6. Name the colours by role in `tailwind.config.js` (action, ink, surface, brand, accent) with a comment saying where each was sampled.
