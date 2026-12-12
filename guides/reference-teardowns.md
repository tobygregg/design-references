# Reference teardowns: upclimbing.gg and Ridgeline Roofing

Observed live on 12 Dec 2026 (computed styles, theme CSS, screenshots). **Facts** are what was read from the page or CSS. **Reading** is interpretation. Details are in `research/notes/upclimbing_ridgeline_teardown.md`. Take screenshots into `heroes/` when you next open these sites (the research session could view them but could not save images into the repo).

## upclimbing.gg (a climbing venue, Guernsey)

**Facts**
- Hero: `min-height: 100svh`, one full-bleed photo (a child on a lime wall), content bottom-left. Overlay gradient from about 50% ink at the top, 20% around a third down, 92% at the bottom, plus a faint grain.
- Hero content: a small script label, a two-line headline ("Climbing fun for everyone", Rubik Distressed, `clamp(3rem, 8.6vw, 7.4rem)`, line-height 0.92), one paragraph, two buttons (lime filled, white outline), a hand-drawn lime underline under one word, a tilted sticker, a tilted tag, and a ticker strip.
- Type: Rubik Distressed for headings, Rubik for body (16px / 1.65), Caveat for small script labels.
- Palette: lime `#A4C81E`, teal `#15738B`, orange `#F47C20` (the Book button), ink `#1B1A22`, warm paper `#F8F6EF` and `#EFEBE0` for alternate sections. The colours come from the hero photo.
- Layout tokens: container 1240px, gutter `clamp(20px, 5vw, 64px)`, hard offset shadow `5px 5px 0 ink`, torn-edge section dividers, pill buttons.
- Motion: one easing `cubic-bezier(0.22, 1, 0.36, 1)`; hero items fade up 0.9 to 1s in a stagger; the underline draws over 1.1s; a 22s slow photo drift; reduced motion respected.
- Page order: hero, ticker, "Pick your climb" (six audience cards), founder story, kids, three steps, opening times (a plain list with honest notes such as last entry), find us (address text plus an "Open in Google Maps" link, no embed), gallery with captions, school quotes, closing call to action. Separate pages for prices, memberships, FAQ. Light sections alternate with dark/teal.
- Copy: plain British specifics, not slogans.

**Reading: what to copy**
- A real full-bleed photo with a bottom-weighted gradient and text anchored on the dark part.
- Palette lifted from the photo, so photo and UI belong together.
- One easing curve; a short staggered entrance; nothing loops.
- Hours as plain text with honest caveats; address as text with a directions link.
- Prices on their own page, not crammed into the home page. This is the multi-page pattern Toby likes.

**Reading: what not to copy**
- The hero carries about nine elements (label, headline, paragraph, two buttons, two stickers, ticker, scroll cue). It works because the photo is strong, but it is the upper limit. Our default is fewer.
- On a 375px phone the first screen was photo plus ticker, with the headline below it (seen in one screenshot).
- Sticker + ticker + torn edges + scribble + all-caps distressed headings together is busy, and the headings are hard to read at length.
- Header button text was about 11.8px. The prices page had an odd hero photo and possibly duplicated figures (not verified by eye).
- It is an Elementor build with a lot of CSS overrides; irrelevant for us (static HTML).

## Ridgeline Roofing (SarniaSites build, sarniasites.github.io/ridgeline-roofing)

Unconfirmed that this is the site Toby meant; it is the only one verified. If he meant a different Ridgeline Roofing, add its screenshot here.

**Facts**
- Near-black hero (`#0D1017`), `min-height: 100svh`. A 38rem text column on the left; on the right a roof photo cropped into a **gable shape** that bleeds off the edge, with a blue ridge line (`#1254D3`) drawn over it that draws in over 1.1s.
- Text: a small mono eyebrow, a headline "Roofing across Guernsey" (`clamp(3rem, 6.2vw, 6.6rem)`, 0.92 leading, -0.035em tracking, weight 850) with a thin second line, one lead sentence, two buttons (filled phone button, outline "Get a quote"), 3px radius.
- Fonts: Zalando Sans Expanded, Rethink Sans, Azeret Mono. Palette: ink, warm off-white `#F1F1EE`, action blue, one rust accent `#C2512A`.
- Motion: 14px fade-rise over 0.7s with staggered delays; the gable photo rises over about 1s; pointer parallax on fine pointers only; all off for reduced motion. Page: hero, five services, photo strip, five-stage process, gallery, about, quote form plus phone, WhatsApp, email.

**Reading**
- Restrained by content: no stats, no badges, no logo wall. Distinctive by one trade-specific device (gable crop plus ridge line). Still text-left, image-right, which is the layout the AI-hero articles flag; what saves it is the non-rectangular crop, the very tight oversized headline and the trade drawing.
- Transferable: short headline naming trade and place, two buttons, one drawn line, tiny buttons radius, one easing curve, desktop-only parallax.

## What the two have in common (the transferable rules)

1. One real photo carries the hero; the overlay is designed, not flat.
2. A 3 to 6 word headline set very large with tight leading.
3. At most two buttons, one filled (call), one outline.
4. At most one hand-made or trade-specific graphic, drawn in once.
5. Two type families plus one small accent (script or mono).
6. Tinted ink and warm off-white instead of #000 and #fff; one action colour.
7. One easing curve, a short staggered rise, reduced motion handled.
8. Plain specific copy and honest hours.
9. The headline and the call button on the first mobile screen (upclimbing fails this).
