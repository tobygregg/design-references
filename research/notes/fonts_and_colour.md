# Fonts and colour playbook for small local-business sites (free fonts) - research notes, Dec 2026

Method notes for the writer: network was restricted (fonts.google.com, api.fontshare.com, api.fontsource.org returned 403 to the sandbox; fontshare.com pages are JS-only and returned no content). Google Fonts availability, weights and variable status in the shortlist were therefore verified through the Fontsource npm packages, which mirror Google Fonts (static = @fontsource/NAME, variable = @fontsource-variable/NAME, inspected from the published tarballs on 2026-12-12). That is a proxy, not the Google Fonts page itself. Reddit, Fonts In Use and real-site CSS could not be retrieved (see Gaps). Several "AI slop" articles below are blog posts of unclear authorship; I flag where it matters.

## Q1. What do designers and critics say are the AI/template-default fonts and colours in 2025-2026?

### Takeaway
There is no Typewolf or Fonts In Use statement naming "AI fonts"; the evidence is blog/analysis posts that agree on a small set: Inter everywhere, Space Grotesk, Instrument Serif and Geist combos, a serif-italic accent word in an Inter hero, and indigo/purple gradients. Fraunces, Bricolage Grotesque, DM Sans and Playfair+Inter were not criticised by name in anything I could fetch, so treat those as "common/studio-overused" (your own list) rather than "critic-confirmed".

### Cited Findings
- Adrian Krebs scored 1,590 Show HN sites for AI design patterns; he flags Inter used for everything (esp. centred hero headlines), combos such as Space Grotesk, Instrument Serif and Geist, and a serif italic accent word in an otherwise Inter hero. Colours flagged: "VibeCode Purple", permanent dark mode with grey body text and all-caps section labels, gradients on everything, big coloured glows/coloured shadows, barely-passing dark-theme contrast. 22% of sites hit 4+ patterns; author estimates 5-10% false positives. Fraunces not mentioned. — [Krebs, Design slop](https://adriankrebs.ch/blog/design-slop/)
- 925 Studios (agency blog; authorship unverified) calls Inter "the safest possible answer" when no brand direction is given, blames Tailwind's bg-indigo-500 default for indigo UIs, and calls the blue-to-purple gradient "the single loudest AI tell in 2026". — [925 Studios](https://www.925studios.co/blog/ai-slop-design-tells)
- A DEV Community post flags purple-to-blue gradient heroes, `bg-indigo-600 hover:bg-indigo-700` CTAs, default Tailwind `slate`/`emerald`, Inter with font-bold headings and default line-height/tracking. Its own fix is Fraunces + IBM Plex Sans, i.e. Fraunces is itself a recommended "escape" there, which supports your decision to retire it. — [DEV, Alan West](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)
- Fontalternatives (blog) names Inter, Helvetica Neue, SF Pro and Roboto as the overused neo-grotesque defaults and suggests Space Grotesk, Jost, Plus Jakarta Sans, EB Garamond, Source Serif, Cabin, Nunito Sans, Barlow, IBM Plex Sans as departures, and DM Sans as the "safest departure". NOTE conflict: it recommends Space Grotesk and DM Sans, which Krebs and your list treat as defaults. — [Fontalternatives](https://fontalternatives.com/blog/neo-grotesk-fatigue-2026/); contradicted for Space Grotesk by [Krebs](https://adriankrebs.ch/blog/design-slop/)
- DesignRush: AI-startup homepages commonly use oversized grotesque headlines with serif accents for warmth, over off-white/cream/warm-grey/black, with one sparing accent (orange, purple, deep green). So "cream + serif + grotesque" is itself becoming a template. — [DesignRush](https://www.designrush.com/agency/website-design-development/trends/ai-startup-homepage-design)
- DesignArena (as reported by Digg) associates model outputs with styles: cream + italic serif (OpenAI), dark background + glowing purple accent (Anthropic), navy dashboards (Google). No fonts/hex given. — [Digg summary](https://digg.com/ai/l16co22b)
- Typewolf's own "40 best free Google Fonts" list includes DM Sans, Inter, Space Grotesk, Fraunces, Playfair Display, Poppins, Montserrat, Roboto, Open Sans, Raleway, Manrope, Work Sans, etc., and does not discuss overuse; it lists Bricolage Grotesque, Instrument Sans/Serif, Plus Jakarta Sans, Outfit among newer fonts. Popularity on Typewolf is not criticism. — [Typewolf free Google Fonts](https://www.typewolf.com/open-source-web-fonts); [Typewolf (alt URL)](https://www.typewolf.com/google-fonts)
- Typewolf's "most popular" sidebar is commercial (Apercu, GT America, Futura, Helvetica Neue, Avenir); BGR reports Apercu as the most popular web font of 2026 per Typewolf's data. Typewolf's "underused" list is all paid/foundry fonts. — [Typewolf underused](https://www.typewolf.com/top-10-favorite-fonts); [BGR](https://bgr.com/2238361/most-popular-web-font-2026/)
- Colour-default summary across sources: indigo/violet gradients, dark mode + neon/glow, cream + italic serif, slate-900 + emerald. — see Krebs, 925 Studios, DEV, DesignArena links above.

### Inferences
- Treat as "avoid as primary" for studio work: Inter, Space Grotesk, Instrument Serif, Geist (critic-named); Fraunces, Bricolage, Figtree, Young Serif, Hanken, Archivo, Public Sans, Manrope (your list); and by popularity DM Sans, Poppins, Montserrat, Roboto, Open Sans, Playfair Display, Plus Jakarta Sans, Outfit. Playfair + Inter pairing was not specifically criticised in sources, but both halves are on the lists above.
- The tell is the combination: neo-grotesque + serif-italic accent + cream/dark + gradient. A single common font on a distinctive layout is less damaging than the full recipe.
- Cream background + serif display is now itself an AI-site cliché (DesignRush); for trades/outdoor, a non-cream tinted neutral is safer.

### Gaps
- No Reddit r/typography or r/web_design thread retrieved; no Fonts In Use article naming "AI fonts". Evidence is blogs only, some of unclear authorship (925 Studios, DEV, Fontalternatives, DesignRush).
- No data on Fraunces/Bricolage/DM Sans specifically being called AI defaults.

## Q2. Which fonts do real local-business / trade / outdoor sites use?

### Takeaway
I could not retrieve real-site CSS or Typewolf "in the wild" pages in this session, so I have no sourced list of fonts used by well-regarded trade/outdoor sites. The shortlist below is therefore justified by fit and verified availability, not by observed usage.

### Cited Findings
- Fonts In Use's local-business tag page returned only Rolling Stone magazine items, not signage or trades. — [Fonts In Use tag page](https://fontsinuse.com/tags/66/local-business)
- Typewolf says examples of each free font in use are linked from each entry on its Google Fonts list (not retrieved per font). — [Typewolf](https://www.typewolf.com/open-source-web-fonts)

### Inferences
- Writer should not claim "real trade sites use X" from this research. A follow-up task could curl 10-15 real Guernsey/UK trade sites and grep `font-family`.

### Gaps
- Fonts In Use / Typewolf in-the-wild / real-site CSS not checked (tooling and time limits).

## Q3. How should a builder choose a font from the business's logo/brand personality?

### Takeaway
Match the logo's structure (geometric vs humanist, rounded vs sharp, condensed vs wide, serif vs sans) rather than copying it, keep the logo as the one distinctive voice, and choose one display/heading face plus one quiet text face. Sources I could fetch give little explicit logo-matching method, so the method below is largely inference.

### Cited Findings
- Practical Typography's baseline: use a "professional font" and avoid goofy, monospaced, most free and system fonts; this is a warning that free fonts need curation. — [Butterick, summary of key rules](https://practicaltypography.com/summary-of-key-rules.html)
- Typewolf's top-40 list marks which fonts are body-text friendly (asterisk) versus display-only (e.g. Syne, Space Grotesk, Cormorant, Playfair Display, Manrope marked as not body). — [Typewolf](https://www.typewolf.com/open-source-web-fonts)
- Creative Bloq says logos reflect what a company stands for and advises checking that colour fits emotion and target market (colour, not type). — [Creative Bloq](https://www.creativebloq.com/advice/choose-the-perfect-colour-palette-for-your-website)

### Inferences
- Procedure: (1) classify the logo (e.g. slab/condensed = sturdy; rounded = friendly; high-contrast serif = elegant; script = leave the logo alone and use a calm text face). (2) Pick a heading face with the same temperature but different shape, never a near-clone of the logo type. (3) Pick a text face for readability (see shortlist; body-friendly means 400/500/700 plus italics). (4) Test with the business's real name and a real phone number/price string at heading size.
- If the logo is a script or hand-lettering, avoid also using a script for headings; use a sturdy sans or serif.

### Gaps
- No source found giving a designer's step-by-step method for matching site fonts to a client logo.

## Shortlist of less-overused, reliable free fonts (verified on Fontsource mirror of Google Fonts)

### Takeaway
Below are 38 fonts, none on your overused list. "Static" = individual weight files; "Var" = a variable woff2 exists in @fontsource-variable. Weights/italics are from the package files inspected 2026-12-12. Pairing suggestions are my judgement. Fontshare/Velvetyne/Collletttivo/Open Foundry picks could not be verified (see Gaps).

### Cited Findings
Sources for every row: Fontsource packages on npm, e.g. [@fontsource/barlow](https://www.npmjs.com/package/@fontsource/barlow) and [@fontsource-variable/bitter](https://www.npmjs.com/package/@fontsource-variable/bitter) (replace name in URL for each font). Presence of Barlow, Roboto Slab etc. on Google Fonts is implied by Fontsource mirroring and, for Typewolf-listed fonts, by [Typewolf](https://www.typewolf.com/open-source-web-fonts).

Sturdy trades
- Barlow / Barlow Semi Condensed / Barlow Condensed: static 100-900 + italics; no variable. Pair: Barlow Condensed 600-700 headings + Barlow 400 text; or Barlow Condensed + Bitter.
- Roboto Slab: static 100-900 (no italics); Var wght. Pair: Roboto Slab 700 + Barlow or Work Sans text.
- Bitter: static and Var 100-900 + italics. Pair: Bitter headings + Barlow / Karla text. (Also a good body serif.)
- Zilla Slab: static 300-700 + italics; no variable. Pair: Zilla Slab + Work Sans.
- Rokkitt: static and Var 100-900 + italics. Pair: Rokkitt headings + Nunito Sans.
- Saira Condensed: static 100-900 (no italics); no variable. Pair: Saira Condensed + Libre Franklin.
- Overpass: static and Var 100-900 + italics (highway-sign feel). Pair: Overpass 700 + Bitter.
- Work Sans: static and Var 100-900 + italics. Pair: with Roboto Slab or Zilla Slab.
- Libre Franklin: static and Var 100-900 + italics. Pair: with Bitter or Zilla Slab.
- Chivo: static and Var 100-900 + italics (also on Typewolf top 40). Pair: Chivo + Source Serif 4.

Friendly food / cafe
- Fredoka: static 300-700; Var wght + wdth. Pair: Fredoka headings + Nunito Sans text.
- Baloo 2: static 400-800; Var wght. Pair: Baloo 2 + Karla.
- Nunito Sans: static 200-900 + italics; Var (wght, wdth, opsz, YTLC). Pair: Nunito Sans text with DM Serif Display or Rufina headings.
- Quicksand: static 300-700; Var wght. Pair: Quicksand headings + Lora text.
- Caveat (accent only, one short line): static 400-700; Var. Pair: Caveat accent + Karla.
- DM Serif Display: static 400 + italic; no variable. Pair: with Nunito Sans or Karla.
- Rufina: static 400/700; no variable. Pair: Rufina + Karla.
- Alegreya: static and Var 400-900 + italics. Pair: Alegreya headings + Alegreya Sans text.
- Karla: static and Var 200-800 + italics. Pair: with Lora/Rufina/DM Serif Display.
- Lora: static and Var 400-700 + italics. Pair: Lora + Nunito Sans.

Elegant salon / beauty
- Cormorant Garamond: static and Var 300-700 + italics. Pair: Cormorant 500/600 headings + Jost or Tenor Sans text (use 18px+ text; thin at small sizes).
- Marcellus: static 400 only. Pair: Marcellus + Jost.
- Italiana: static 400 only (display, large sizes only). Pair: Italiana + Nunito Sans.
- Tenor Sans: static 400 only. Pair: with Cormorant Garamond or EB Garamond.
- Jost: static and Var 100-900 + italics (Futura-like). Pair: Jost + Cormorant Garamond.
- Bodoni Moda: static and Var 400-900 + italics; Var opsz. Pair: Bodoni Moda + Jost.
- Gilda Display: static 400 only. Pair: Gilda + Karla.
- Josefin Sans: static and Var 100-700 + italics. Pair: Josefin + EB Garamond.

Outdoorsy / sport
- Big Shoulders Display: static and Var 100-900. Pair: Big Shoulders 800 + Work Sans or Barlow.
- Anton / Bebas Neue / Staatliches: static 400 only each (heavy display; use sparingly, large only). Pair: with Barlow or Libre Franklin.
- Epilogue: static and Var 100-900 + italics. Pair: Epilogue + Source Serif 4.
- Lexend: static and Var 100-900 (readability-oriented). Pair: Lexend + Bitter.

Charity / community
- Literata: static and Var 200-900 + italics; Var opsz. Pair: Literata headings + Albert Sans or Red Hat Text.
- Source Serif 4: static and Var 200-900 + italics; Var opsz. Pair: with Nunito Sans / Albert Sans.
- Merriweather: static and Var 300-900 + italics (wght, wdth, opsz). Pair: Merriweather 700 + Nunito Sans.
- Alegreya Sans: static 100-900 (no 600) + italics; no variable. Pair: with Alegreya.
- Red Hat Text: static and Var 300-700 + italics. Pair: with Literata.
- Albert Sans: static and Var 100-900 + italics. Pair: with Source Serif 4.
- Onest: static and Var 100-900, no italics. Pair: with Literata (note: Cyrillic-origin neo-grotesque, fairly new, check for AI-adoption).
- Schibsted Grotesk: static and Var 400-900 + italics. Pair: with Newsreader.

Premium / professional
- Newsreader: static and Var 200-800 + italics; Var opsz. Pair: Newsreader + Schibsted Grotesk or Albert Sans.
- EB Garamond: static and Var 400-800 + italics. Pair: EB Garamond + Work Sans.
- Libre Baskerville: static and Var 400-700 + italics. Pair: with Libre Franklin.
- Crimson Pro: static and Var 200-900 + italics. Pair: Crimson Pro + Albert Sans.
- Fontalternatives independently names EB Garamond, Source Serif, Cabin, Nunito Sans, Barlow, IBM Plex Sans as departures from Inter. — [Fontalternatives](https://fontalternatives.com/blog/neo-grotesk-fatigue-2026/)
- Cabin: static 400-700 + italics; Var wght+wdth. Pair: Cabin + Source Serif 4.
- Collletttivo fonts are SIL OFL, free for personal and commercial use on digital media, credit designer and foundry. — [Collletttivo licensing](https://collletttivo.it/licensing)

Embed and performance
- Self-hosting Google Fonts is recommended by Go Make Things because loading from Google sends visitor IPs to Google, which a German court ruled violated GDPR. — [Go Make Things](https://gomakethings.com/google-fonts-and-gdpr/); ruling reported by [The Register](https://www.theregister.com/2022/01/31/website_fine_google_fonts_gdpr/)
- web.dev: `font-display: optional` gives best performance (100ms block, no swap shifts); `swap` shows text immediately with possible shifts; combine them (swap for brand, optional for body); use `unicode-range` subsetting (Latin 100-1,000 glyphs); check licence permits subsetting; one variable font can replace several statics but is bigger individually; use `size-adjust` fallback metrics to reduce CLS; preload sparingly. Also says self-hosting's benefit is "less clear cut" (CDN + HTTP/2 matter). — [web.dev font best practices](https://web.dev/articles/font-best-practices)
- Fontsource packages ship per-weight `latin-*.woff2` files (and `wght-normal` variable files), which is a ready-made self-host route. — [Fontsource npm example](https://www.npmjs.com/package/@fontsource-variable/bitter)

### Inferences
- Static is better than variable when you use 2-3 weights of a font (e.g. Barlow Condensed 600 + Barlow 400/700); variable only when using 3+ weights or fine weight tuning.
- Embed approach (my recommendation, standard practice, not fetched): `npm i @fontsource/barlow-condensed` or download woff2 from Fontsource/google-webfonts-helper, serve from the site's own domain, `@font-face { font-family; src: url(x.woff2) format("woff2"); font-weight; font-display: swap; }`, preload the one heading file, and add a metric-matched fallback via `size-adjust`/`ascent-override`. Keep to <= 3 files (~15-30 kB each).
- Fontshare CSS embed form is `https://api.fontshare.com/v2/css?f[]=name@weights&display=swap` from memory; I could not verify it. Better: download the family zip and self-host woff2.
- Fonts that are display-only (Anton, Bebas Neue, Staatliches, Italiana, Gilda, Cormorant at small sizes) must not be used for body text.
- Beware: Onest, Schibsted Grotesk, Albert Sans, Red Hat and Epilogue are newer grotesques that could be adopted as the "next default"; use Bitter/Barlow/Nunito Sans/Literata-class faces for a more distinct result.

### Gaps
- Fontshare (Satoshi, General Sans, Cabinet Grotesk, Switzer, Erode, Gambetta, Sentient, Zodiak etc.), Velvetyne, Open Foundry: could not verify availability, weights or licence (Velvetyne FAQ page held no licence text; fontshare.com is JS-only). I made no recommendations from these. Note Satoshi/General Sans/Cabinet Grotesk are widely used by designers and likely to be common.
- Bunny Fonts (privacy-friendly Google Fonts mirror): not researched.
- Verified through Fontsource npm mirror, not fonts.google.com; double-check the live Google Fonts page for any font before shipping.

## Type scale, sizes, line-height, tracking

### Takeaway
Butterick: body 15-25px on web, line spacing 120-145%, 45-90 characters per line, add 5-12% tracking to all caps. Utopia: define a small-screen and a large-screen scale and interpolate (e.g. 320px with ratio 1.2 to 1500px with ratio 1.333).

### Cited Findings
- Body text 15-25 px on the web; line spacing 120-145% of point size; line length 45-90 characters; add 5-12% letterspacing to all caps and small caps; avoid underline except links. — [Butterick, key rules](https://practicaltypography.com/summary-of-key-rules.html)
- Line spacing: 120-145%, 135% suggested as comfortable middle; in CSS use unitless `line-height`; fonts that run small need less spacing. — [Butterick, line spacing](https://practicaltypography.com/line-spacing.html)
- Utopia method: define small-screen scale and large-screen scale and let the browser interpolate; example uses 320px/1500px viewports with ratios 1.2 and 1.333; base size left to your fonts and content; it points to Trys Mudford's post for CSS replication. — [Utopia](https://utopia.fyi/blog/designing-with-fluid-type-scales/)
- Inter-with-default-line-height-and-tracking is listed as an AI tell, so deliberate leading/tracking matters. — [DEV](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)

### Inferences
- Practical defaults: body 17-19px (clamp), leading 1.5-1.6 for text, 1.05-1.2 for big headings, tighten large display type slightly (-0.01 to -0.02em), uppercase labels +0.06-0.1em, max line ~65ch. (Leading/tracking for headings are my judgement; Butterick range is for body text.)
- Condensed/display fonts (Barlow Condensed, Big Shoulders) want tighter leading (1.0-1.1) than body.

### Gaps
- Typewolf and Refactoring UI type-scale guidance not fetched; Refactoring UI preview retrieved covers colour only.

## Colour: deriving palettes, avoiding defaults, contrast, 60-30-10

### Takeaway
Start from the client's logo/photos, choose one brand colour plus one action/accent, build 5-10 shades, tint greys toward the brand hue, avoid indigo/purple gradients, neon-on-black and black-and-gold unless the brand is genuinely that, and verify WCAG AA (4.5:1 text, 3:1 large text/UI).

### Cited Findings
- WCAG 1.4.3: 4.5:1 for normal text; 3:1 for large text (18pt or 14pt bold, about 24px / 18.5px). UI components referenced to 1.4.11 (3:1 implied, not stated on that page). — [W3C Understanding 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- Refactoring UI: greys need 8-10 shades; primary colours 5-10; accents "should be used pretty sparingly"; pick a mid-scale base that works as a button background; fill 700 and 300 first; "True black tends to look pretty unnatural", start from a very dark grey. — [Refactoring UI preview](https://www.refactoringui.com/previews/building-your-color-palette)
- 60-30-10: dominant about 60% (often neutral background), secondary about 30% (type, icons, subheads), accent about 10% (CTAs); the rule "is not a strict requirement". — [freeCodeCamp](https://www.freecodecamp.org/news/the-60-30-10-rule-in-design/)
- Creative Bloq: about two dominant colours plus bolder accents; tints/tones/shades balance; roughly 60-30-10; use a mood board. It does not cover logo extraction. — [Creative Bloq](https://www.creativebloq.com/advice/choose-the-perfect-colour-palette-for-your-website)
- Defaults to avoid: indigo/purple gradients, glows, permanent dark mode with grey text and low contrast — [Krebs](https://adriankrebs.ch/blog/design-slop/); indigo-500/600 CTAs, slate-900, emerald — [DEV](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh); blue-to-purple gradient as loudest tell — [925 Studios](https://www.925studios.co/blog/ai-slop-design-tells).

### Inferences
- Logo to palette: sample the logo's dominant colour (eyedropper on the actual file) as brand; pull a second only if the logo has one; take accent from the logo or from a photo (e.g. sea, timber, uniform); do not invent a new hue. Check the logo colour on white and on your dark; if it fails 4.5:1 for text, use a darkened shade for text/links and keep the original for large fills.
- One action colour: reserve for primary buttons, phone/booking links and focus states only; make it differ in hue from the brand colour if brand is already a CTA-like colour.
- Neutrals: tint off-white and dark text toward the brand hue (e.g. warm grey for timber/food, cool grey-green for marine) and avoid pure #000/#fff; not cream by default (cream+serif is a template per DesignRush).
- Black-and-gold and dark-with-neon "defaults": no authoritative source found for black+gold specifically; it is in your studio brief and consistent with the dark/glow tells above. Gold-on-black is only fine where the logo is.
- Tools (named by me, not researched this session): Realtime Colors, Coolors, Huemint, Adobe Color, contrast checkers; none fetched.

### Gaps
- Realtime Colors, Coolors, Huemint, Adobe Color, Butterick colour guidance, Smashing's colour guide: not fetched or evaluated.
- No sourced statement that black+gold or neon-on-dark are "AI defaults" beyond the dark-mode/glow items.
- No designer source on extracting palettes from logos/photos retrieved.
