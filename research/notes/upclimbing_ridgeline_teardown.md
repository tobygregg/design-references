# Teardown: upclimbing.gg and Ridgeline Roofing hero

Method: live pages in the built-in browser pane (desktop + 375px mobile screenshots, computed styles, fetched theme CSS), WebFetch of pages and the SarniaSites repo. Direct curl to upclimbing.gg was blocked by the sandbox proxy; WebFetch and the browser worked. Observed Dec 2026.

## What is upclimbing.gg and how is the hero built?

### Takeaway
A WordPress/Elementor site with a custom theme ("upclimb"). Its hero is a full-viewport photo with a dark gradient, bottom-left text, a distressed display headline, one hand-drawn underline, two buttons and a tilted ticker strip. Its personality comes from a small repeated kit (distressed type, torn edges, hand script, hard shadows, lime/teal/orange), not from layout tricks.

### Cited Findings
- Stack: Elementor 4.4.3, Header Footer Elementor plugin, custom theme CSS at /wp-content/themes/upclimb/assets/css/site.min.css (~83 KB). Google Fonts loaded: Rubik Distressed, Rubik (400/500/700/900), Caveat 700. — [upclimbing.gg](https://upclimbing.gg) (computed from stylesheet links)
- Hero CSS: `.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;color:#fff;overflow:hidden}`. Image is absolutely positioned (`object-fit:cover; object-position:center 30%`), with a 22s `kenburns` animation, transform-origin 60% 40%. — [site.min.css](https://upclimbing.gg/wp-content/themes/upclimb/assets/css/site.min.css)
- Overlay: `linear-gradient(180deg, rgba(27,26,34,.5) 0, rgba(27,26,34,.2) 35%, rgba(27,26,34,.92) 100%)` (light at top and middle so the photo stays vivid, near-opaque at the bottom where the text sits). Plus a grain texture at 14% opacity, `mix-blend-mode:overlay`. — same CSS
- Hero content padding: top `clamp(120px,14vw,180px)`, bottom `clamp(72px,8vw,110px)`. Title `font-size:clamp(3rem,8.6vw,7.4rem); line-height:.92; margin-bottom:26px`, with a soft text-shadow. Computed at the desktop pane width: 88px size, 81px line-height, 0.44px letter-spacing, weight 400. — same CSS / computed style
- Hero content, in order (screenshot + page text): small label "Guernsey's indoor climbing centre"; H1 "Climbing fun for everyone" over two lines, with "EVERYONE" underlined by a lime hand-drawn scribble that draws in; one ~25-word paragraph; two buttons ("Book your first climb" lime filled, "See prices" white outline); a rotated teal circular sticker ("No experience needed", `pop` animation .7s at 1.6s); a tilted lime tag ("Kit included on your induction"); a "have a look" hand-script cue with arrow. Below the fold edge: a tilted teal marquee strip of pills (first-visit inductions, kids clubs from age 2, holiday camps, adult courses, birthday parties, Climb & Curry nights, corporate days). — browser screenshot, get_page_text
- Photo: a real child climber on a lime-green wall, with holds in colour. The photo supplies the brand colours (lime wall = brand lime). — browser screenshot
- Hero is NOT the AI cliche: no split layout, no rounded image card, no badge pill, no stat row, no gradient blob. Text is anchored bottom-left over a full-bleed photo, the type is huge and rough, and the supporting marks are rotated and imperfect. — inferred from screenshot (see Inferences)
- Hero motion (CSS): label fadeUp .9s at .4s; `lineUp` 1s on the headline lines; paragraph fadeUp 1s; buttons 1.15s; extras 1.6s; underline `draw` 1.1s at 1.2s; all easing `--ease: cubic-bezier(0.22, 1, 0.36, 1)`. Keyframes present: kenburns, kenburnsSoft, lineUp, fadeUp, marquee, draw, pop, bob, up-scribble. A `prefers-reduced-motion:reduce` block exists. — site.min.css
- Interaction transitions: .25s to .5s on the same ease (buttons .25s transform + box-shadow; image transforms .35s to .5s; accordion `grid-template-rows .4s`). — site.min.css
- Colour tokens (`:root`): lime #A4C81E (600 #8AAA14, 700 #6E8810, 100 #F1F6DC); teal-purple #15738B (700 #0F5A6E, 100 #E2F0F3); ink #1B1A22 (800 #24232C, 700 #302F3A); paper #F8F6EF; paper-2 #EFEBE0; orange #F47C20; teal strip #19809B; sky #3B9BE0; muted text #625F6E; line rgba(27,26,34,.14). Page background #F8F6EF (warm off-white, not white); body text #24232C. — site.min.css, computed style
- Type: display `Rubik Distressed` (Impact fallback), body `Rubik`, hand `Caveat` 700. Body 16px / line-height 26.4px (1.65). H2 computed 47px / 46px line-height (~0.98), weight 400, all caps. Buttons: 11.84px bold, pill (999px radius), padding 11px 18px, orange #F47C20 with ink text in the header. — computed style
- Layout tokens: container 1240px; gutter `clamp(20px,5vw,64px)`; header height 84px; hard offset shadow `5px 5px 0 #1B1A22` (no soft blur); torn-edge clip-path polygons (`--tear-top`, `--tear-bottom`) on section edges. Breakpoints: 380, 520, 640, 720, 900, 960, 1000, 1080px. — site.min.css
- Homepage section order: header, hero, ticker strip, "Pick your climb" (six image cards: First visit, Kids & Teens, Adults, Memberships, Parties, Schools & Corporate), "Good for the body. Better for the head." (founder story + photo), Kids section (Saturday club photo), "Three steps to the wall" (waiver, induction, climb; each with its own button), opening times (table-like list), "Find us" (address, phone, email, Google Maps link, no embedded map), "On the wall" photo gallery with captions, "In their words" three short school quotes, "Ready when you are" CTA band, gift voucher mention, footer. — get_page_text
- Alternation: paper sections alternate with dark/teal sections, separated by torn edges; headings come with a small Caveat script eyebrow ("What's on the wall", "Why we do it", "New here?", "Recent-ish", "From visiting schools"). — get_page_text, screenshot
- Nav: skip links, logo, dropdowns (Climbing: Adults, Kids & Teens, Parties, Groups, Schools; Info: Opening times & Find us, FAQ, Vouchers, T&Cs), Prices, Memberships; "Book Now" orange pill + "Waiver" button; round lime hamburger on mobile. — WebFetch, mobile screenshot
- Footer: short blurb, Facebook/email, four columns (Climbing, Information, Visit with address/phone/email, Opening Times Mon–Fri 10:00–20:30, Sat–Sun 09:00–18:30), copyright line. — get_page_text
- Contact/hours: hours as a plain list with an honest caveat ("Last entry is one hour before closing", "check Facebook if you're making a special trip"); address, phone, email as text; "Open in Google Maps" link rather than an iframe. — get_page_text
- Copy tone (short snippets): founder story ("wanted somewhere...they'd actually enjoy doing it"), "Something for everyone!", "leave the rings at home", gallery captions like "the steep bit". Plain British, specific, small jokes. — get_page_text
- Prices page: no photo hero, just "What it costs" H1, one intro paragraph, two CTAs, a jump-link bar, then ten card-blocks with an eyebrow, an H3, a line and label/price rows. — WebFetch of /prices/
- Mobile (375px, screenshot): header shows logo, orange "Book Now" and round lime hamburger. The first screen is the photo plus the tilted ticker at the bottom; the headline, paragraph and buttons are below the first screen and appear after about 3 scroll ticks. Buttons stack full-width-ish (lime filled, white outline). Cards are single column with rotated lime tag ("Start here"). — browser screenshots

### Inferences
- Rules that make it feel human-made: one real, characterful photo with its own colour; limited palette lifted from the photo; display face with texture used only for headings; hand script used sparingly as an annotation; things slightly rotated (ticker, stickers, tags); hard-offset shadows instead of soft ones; warm paper background; honest, specific copy.
- The hero differs from the AI cliche in four ways: full-bleed photo (not boxed), text at the bottom-left anchored to the photo's dark gradient, one idiosyncratic detail (hand-drawn underline), and no feature-chip/stat clutter.
- Even so, the hero carries more than "one headline, one button": label, headline, paragraph, 2 CTAs, 2 stickers, scroll cue, and ticker (about 9 elements). Restraint comes from hierarchy and a single image, not from tiny content.
- Some details may be the AI-assisted "toolkit" look (ticker + stickers + torn edges + scribble together); it is cohesive, but it is a lot of devices.

### Gaps
- Not verified: individual subpages beyond /prices/ (timetable, about, contact, FAQ, memberships); actual image file sizes/formats; whether there is a separate timetable page (none appeared in nav).
- Mobile hero first-screen behaviour was seen in one screenshot at 375x812; the text may have been mid-animation or pushed below by `align-items:flex-end` on a taller-than-viewport hero. Treat as likely but not proven.
- Mid-page section CSS (card padding, section vertical rhythm values) not read; the spacing scale beyond the container/gutter/hero padding is unverified.

## What is not great about upclimbing.gg?

### Takeaway
Likely weak points are copy errors on the prices page, an over-decorated device stack, and a mobile hero that shows no text on the first screen. These are my observations, not the user's list.

### Cited Findings
- Prices page: all three birthday-party tiers (Tiny Climbers, Age 4+, Age 6+) appear to show identical figures (£228, £19), which may be a copy error; corporate "Gold" shows "Enquire", single-month membership shows "Ask"; some rows lack separators; minimum group sizes vary (9 vs 12) unexplained; the hero photo (chalk bag) doesn't relate to price content; page says booking system is authoritative. — WebFetch of /prices/ (summary by fetch model; not manually verified)
- Mobile: the first viewport is photo + ticker only; the headline and CTAs are below the fold (screenshots at 375x812). — browser
- CMS weight: Elementor loads many CSS files (12 stylesheets seen on the homepage) plus a 83 KB theme CSS with `:root:root:root` specificity hacks and a long `!important` reset block, a sign of fighting the page builder. — computed stylesheet list, site.min.css
- Rubik Distressed is a Google Font with heavy texture; at body-adjacent sizes it would be unreadable, so it is only used at 47px+; H2s are all caps in the same texture. All-caps distressed headings in long strings ("Ask a kid what they want to do - it's 'climb!'") get hard to read. — computed style
- Button text in the header is 11.84px, which is small. — computed style
- Many rotated/stickered elements; there is a risk of gimmick overload. (Opinion.)

### Inferences
- The user's "not great" bits are probably among: the busy sticker/ticker layer, the CMS-looking stack, the prices page density, and/or mobile text below the fold. I could not confirm which.

### Gaps
- Did not run Lighthouse or measure CLS/LCP; did not test the booking third-party flow.

## Ridgeline Roofing: which site, and how is its hero built?

### Takeaway
The likely target is the SarniaSites build (live at sarniasites.github.io/ridgeline-roofing, repo SarniaSites/ridgeline-roofing). Web search surfaced only unrelated US roofing firms and templates; no real "Ridgeline Roofing" site with a notable hero was verified. The SarniaSites hero is a dark split hero: text left, a roof photo clipped into a gable (house-shape) on the right with a drawn blue ridge line, which is distinctive but is still a text-left/image-right layout.

### Cited Findings
- Search for "Ridgeline Roofing website" returned directory listings (GAF, BBB, HomeAdvisor), a Framer template "ridgeline build", press releases for US firms, none opened or verified. — [WebSearch](https://www.framer.com/community/marketplace/templates/ridgeline-build/) (one example result)
- The SarniaSites build is titled "Ridgeline Roofing Ltd. | Roofing in Guernsey", copyright "© 2026 Ridgeline Roofing Ltd. Guernsey". — [live site](https://sarniasites.github.io/ridgeline-roofing/)
- Hero markup: `<section id="top" class="relative isolate flex min-h-[100svh] flex-col overflow-hidden bg-ink text-surface-50 lg:flex-row lg:items-stretch">`. Photo block uses a `hero-gable` clip-path polygon (peak at 12% height) holding a slated-roof photo (WebP 600w/1200w, `fetchpriority="high"`, `data-parallax="10"`), a `.hero-shade` gradient (hidden at lg), and an inline SVG ridge line (blue #1254d3, stroke 6). A strip of slate shapes sits on the bottom edge. — [raw index.html](https://raw.githubusercontent.com/SarniaSites/ridgeline-roofing/main/index.html), [styles.css](https://raw.githubusercontent.com/SarniaSites/ridgeline-roofing/main/assets/css/styles.css)
- Text column `max-w-[38rem]`: mono eyebrow "Roofing contractor · Guernsey · Est. 2015"; H1 "Roofing across Guernsey" in three big lines plus a thin line "from minor repairs to full re-roofs"; one short lead paragraph; two buttons: primary phone call, outline "Get a quote". No stats, no badges. — raw index.html + desktop screenshot
- Desktop screenshot confirms: near-black background (#0D1017), logo and four anchor links plus a blue phone button in the header, text left, house-shaped photo on the right bleeding off the right and bottom edges. — browser screenshot
- Fonts: Zalando Sans Expanded (display, 700/850 weight on h1-big, 250 on h1-thin), Rethink Sans (body, 400–800), Azeret Mono 500 (eyebrow/mono). — styles.css
- h1-big `clamp(3rem,6.2vw,6.6rem)`, line-height .92, letter-spacing -.035em, weight 850; h1-thin `clamp(1.35rem,2.3vw,2.3rem)`, line-height 1.1, weight 250. — styles.css
- Palette: ink rgb(13,16,23) #0D1017; ink-600 rgb(58,65,80); ink-700 rgb(35,41,55); surface rgb(241,241,238), surface-50 rgb(248,248,246), surface-200 rgb(229,229,225), surface-300 rgb(214,214,209); slate rgb(74,72,73) with lighter steps to rgb(140,139,142); action blue rgb(18,84,211) #1254D3, light rgb(121,157,225), hover rgb(11,63,176), button shadow #0a3289; accent #c2512a, highlight rgb(229,154,118), error #9c3d1c, success #2f7d55. — styles.css
- Buttons: min-height 3rem, padding-x 1.5rem, radius 3px (square-ish, not pills), weight 700, transition .18s cubic-bezier(.2,.7,.2,1), hover lift 2px, active press 1px. — styles.css
- Motion: `.hero-in` fade + rise 14px over .7s with staggered `--d` delays (250 to 820ms); gable photo `gableUp` 1.05s from .1s; ridge line draws over 1.1s from .75s (second path 1.55s); slates appear .32s each with 22ms stagger; all disabled under `prefers-reduced-motion`. Pointer-based parallax on fine-pointer devices only (photo 10px, ridge 5px factor, image scale 1.06) via requestAnimationFrame. Scroll reveal with IntersectionObserver (-12% bottom margin). Header gets `is-scrolled` after 40px; mobile sticky bar appears past 60% of hero; scrollspy on nav links. — styles.css, [main.js](https://raw.githubusercontent.com/SarniaSites/ridgeline-roofing/main/assets/js/main.js)
- Layout: `.wrap` max 80rem; horizontal padding 1.25rem / 2rem at 640 / 2.5rem at 1024; breakpoints 640 and 1024 only; sections use 5–9rem vertical padding. — styles.css
- Section order: header, hero, "What we work on" (five services with photos), strip of stripped-back-roof photos, "How a roof goes back on" (five stages), recent roofs gallery, decorative battens image, about (since 2015), tag chips, "Get a quote" (phone, WhatsApp, email, Facebook, plus form with job-type dropdown), footer with Call and Get a quote buttons. — WebFetch of the live page
- Copy tone: plain, short sentences, light understatement ("Done and dusted"), local phrasing ("across the island"). — WebFetch of the live page

### Inferences
- Which one did the user like? Uncertain. Hypothesis A: the SarniaSites build (the user's own business, in the project memory) because its hero is restrained (one eyebrow, one headline, one line, two buttons) and the photo is clipped into a roof shape. Hypothesis B: a different real roofing site; not found. Ask the user for a URL or screenshot before finalising.
- Caveat: the SarniaSites hero is text-left / image-right, which is the layout the user wants to avoid in AI-looking sites. What separates it from the cliche: the image is not in a rounded box but a gable-shaped cut that bleeds off the edge, plus a drawn ridge line that echoes the trade, a very dark ground, and an oversized tight headline.

### Gaps
- No real company site named Ridgeline Roofing was fetched; the search results were not opened. Their heroes are unverified.
- Mobile screenshot of Ridgeline not taken; mobile behaviour is known only from main.js (mobile sticky bar after 60% of hero) and class names (`flex-col`, `.hero-shade` visible below lg).
- Photo source (real job vs stock) unverified.

## Transferable rules

### Takeaway
Pick one real photo with a colour the brand can borrow; let one big headline carry the hero; limit supporting elements to a short label, one sentence and two buttons; make one signature detail tied to the trade; keep motion to a single staggered entrance on one easing curve.

### Cited Findings (measured values to copy)
- Hero height `min-height:100svh` with content anchored bottom (upclimbing) or centred-left (Ridgeline). — site.min.css, raw index.html
- Headline size `clamp(3rem, 6–8.6vw, 6.6–7.4rem)`, line-height .92, tight negative tracking on the sans (-.035em). — site.min.css, styles.css
- Gradient overlay light at top, dark at the text edge (`.5 → .2 → .92` of the ink colour), not a flat 50% black. — site.min.css
- Buttons: one filled in the single action colour, one outlined. Ridgeline radius 3px, UP full pill; either way a single shape across the site. — CSS above
- One easing curve for everything (UP `cubic-bezier(0.22,1,0.36,1)`; Ridgeline `cubic-bezier(.2,.7,.2,1)`), durations .18–.5s for interaction, .7–1.1s for entrances, 14px rise, stagger by delay variable. — CSS above
- Off-white ground (#F8F6EF, #F1F1EE) rather than #fff; near-black tinted ink (#1B1A22, #0D1017) rather than #000. — CSS above
- Hours/contact: plain text, honest caveats, link out to Google Maps instead of an iframe (UP); tel/WhatsApp/email/Facebook plus a short form with a job-type dropdown (Ridgeline). — page text

### Inferences
- Rules: (1) real photo, full-bleed or shaped to the trade, never a rounded card; (2) headline of about 3–5 words (UP: 3; Ridgeline: 3 + a thin second line); (3) at most two buttons, one filled; (4) one custom graphic detail (scribble/ridge line), drawn in once; (5) two display faces at most plus a mono or script accent; (6) tinted ink and warm paper, one action colour sampled from the photo or trade; (7) one easing, one entrance stagger, reduced-motion respected; (8) copy with real specifics (ages, hours, "kit included"); (9) put the headline within the first mobile screen (UP fails here).

### Gaps
- Not verified: image treatment details (srcset, aspect ratios) on UP; spacing scale beyond values listed; real-world conversion impact.
