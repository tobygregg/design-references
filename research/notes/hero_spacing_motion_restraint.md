# Restrained heroes, spacing, animation and graphics for small local business sites vs "AI slop" tells

Coverage note: about 25 tool calls. Strong evidence exists for AI-slop tells, NN/g motion and scroll findings, and text-over-image contrast. Evidence is thin or absent for hero word counts, CTA counts, hero height and section padding in px from named human designers. Those are in Gaps, not invented.

## Q1. Hero rules (background photo, text amount, CTA count, overlay/contrast, height, mobile) and why overloaded heroes fail

### Takeaway
Citable human/usability evidence supports: a static hero over a carousel, important content and CTAs above the fold, and strict contrast over photos (4.5:1 body, 3:1 large, with 50% black overlay passing where 30% failed). I found no named-designer source with hard numbers for hero word count, CTA count or hero height. Treat those as my inferences.

### Cited Findings
- NN/g carousel guidance: keep to 5 frames or fewer, and don't auto-forward on mobile or if content looks like an ad. It also says a static hero may be better than a carousel because users may see only the first frame or none. — [NN/g, Designing Effective Carousels](https://www.nngroup.com/articles/designing-effective-carousels/)
- Same article: a single hero image can draw more focused attention and be less distracting than a rotating element. Put key info elsewhere in the UI too. — [NN/g carousels](https://www.nngroup.com/articles/designing-effective-carousels/)
- NN/g viewing-time study (2018, Therese Fessenden): about 57% of viewing time is above the fold, down from 80% in 2010. About 74% falls within the first two screenfuls. Keep major CTAs above the fold. — [NN/g Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/)
- Same study: use visual cues (cut-off content) so the page doesn't look finished before it is ("false floors"). — [NN/g](https://www.nngroup.com/articles/scrolling-and-attention/)
- Text over images (NN/g): non-decorative text needs 4.5:1 contrast, and large text (18pt, or 14pt bold) needs 3:1. Design for the lightest part of the image. — [NN/g Text Over Images](https://www.nngroup.com/articles/text-over-images/)
- Same article: a REI 30% black overlay failed even 3:1 over clouds, and 50% passed. Alternatives are a radial gradient overlay, a blur behind text, or placing text near the lower edge. Light or faded backgrounds don't suit white text. — [NN/g](https://www.nngroup.com/articles/text-over-images/)
- Smashing's two-part series on accessible text over images covers the same techniques (overlays, blur, placement). I saw it only in search results, not read in full. — [Smashing Part 1](https://smashingmagazine.com/2023/08/designing-accessible-text-over-images-part1)
- Slop-tell framing of heroes: a dark, centred hero with a gradient button labelled "Get Started" "could belong to any" product; fix is specific copy and a deliberate layout. — [925 Studios, Jun 2026](https://www.925studios.co/blog/ai-slop-design-tells)
- AI-hero pattern: centred headline, two buttons and a glowing mockup, plus eyebrow pills above the H1. Suggested process fix: brief for one audience, one primary action, one piece of evidence. Review rendered page at about 390px and 1440px. — [Android Experto, Nov 2026](https://androidexperto.com/why-ai-websites-look-alike-and-how-to-break-the-pattern/) (authorship unclear, ad-heavy page; moderate reliability)
- Non-centred hero fix: CSS grid with a text column about 38rem wide and art spanning the remaining columns, instead of a centred stack. — [Alan West, dev.to](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)
- Show HN scan (1,590 submissions, Apr 2026) lists a centred hero in a generic sans, a badge above the H1, and an Inter-centred headline as detected patterns. — [Adrian Krebs](https://www.adriankrebs.ch/blog/design-slop/)

### Inferences
- Rule of thumb consistent with the above: one primary CTA (plus phone number as a text link for trades), a one-line headline and one supporting sentence. A second CTA, eyebrow pill and mockup are the AI-hero signature. This is my synthesis, not a quoted rule.
- For photo heroes: use a uniform dark scrim of about 50% or a bottom-weighted gradient and verify contrast on the lightest part of the photo. Place text at the lower-left over the calmest area. Avoid slideshow heroes; use one real photo.
- Mobile: no autoplay, reduce text further, check at 390px. NN/g says autoplay on mobile is bad; scroll-fade guidance also says avoid on mobile.
- An "overloaded hero" fails because it creates a "false floor," buries the one action, and gets ignored like ad content (carousel autoplay finding). This is inference.

### Gaps
- No named human-designer source found with numeric limits for hero word count, CTA count, or hero height (vh). Searches returned SEO agency listicles; I excluded those.
- Local-business-specific hero guidance came mostly from agency/vendor blogs (GoDaddy, Hibu, Scorpion). I did not read them, so none is cited.
- Reddit r/webdesign threads were not retrievable via search; no Reddit citations.

## Q2. AI-slop tells that humans have written about, and their fixes

### Takeaway
Tells are consistent across independent 2026 sources: Inter, indigo/purple gradients, centred hero, three rounded icon cards, generic copy, glass/glow, badge pills, uniform spacing/radius, and identical fade-in motion. Fixes are consistently "make specific choices": one typeface with opinion, palette from the brand, asymmetry, real copy and real photos, purposeful motion only.

### Cited Findings
- 925 Studios (Jun 14, 2026) lists four tells: unchosen Inter, indigo-to-purple gradients (Tailwind indigo-500 default), a row of three rounded cards with soft shadows and thin-line icons, and weightless headlines. Fixes: chosen typeface, palette from something true about the product, break the three-card reflex, specific copy. — [925 Studios](https://www.925studios.co/blog/ai-slop-design-tells)
- Kosta Canatselis (Jul 23, 2026), seven defaults: no-opinion type, purple-blue gradient, generic headlines, uniform padding/radius/card height, missing states, "everything fades in with the same timing" (or nothing moves), everything visible at once. Fixes: display face plus body face, semantic colour, founder-voice copy, deliberate variation in size and weight, purposeful micro-interactions on buttons and inputs, remove decorative motion, progressive disclosure. — [Hey World](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)
- Adrian Krebs (Apr 20, 2026) scanned 1,590 Show HN sites with deterministic DOM/CSS checks: 22% hit 4+ patterns, 32% hit 2-3, 46% hit 0-1 (author estimates 5-10% false positives). Patterns include "VibeCode Purple," permanent dark mode, glow shadows, icon-topped feature cards, numbered 1-2-3 steps, stat banners, emoji-icon nav, all-caps headings, glassmorphism, shadcn/ui. — [Adrian Krebs](https://www.adriankrebs.ch/blog/design-slop/)
- Creative Boom (Tom May, Apr 21, 2026), creatives' most-tired trends: AI slop, glassmorphism/liquid glass, gradients, lazy minimalism, bento grids, Canva/template culture, and "motion for its own sake." — [Creative Boom](https://www.creativeboom.com/insight/10-trends-creatives-are-so-over-in-2026/)
- Built In (Tanya Donska, Nov 25, 2026): AI output is technically correct but interchangeable. Tells include gradient blobs on landing pages and hero illustrations with abstract shapes and floating figures. She gives no concrete checklist. — [Built In](https://builtin.com/articles/ai-design-slop-era)
- UX Collective (Maya Brennan, Sep 29, 2026): tells include glassmorphism, density (unnecessary elements added), and default styles. Fixes: remove unnecessary elements, pick a specific palette, unique font, and open-source icons, and add photos or graphics for an "analog" feel. — [UX Collective](https://uxdesign.cc/how-to-de-slopify-your-designs-4c40c57c1dc9)
- Alan West (dev.to): defaults to replace: Tailwind indigo/slate, centred stacked sections, `rounded-2xl shadow-lg p-6` cards, Inter everywhere, copy opening with "Empower/Unlock/Transform". Fixes: custom palette, grid hero, left-border or contrast instead of shadowed cards, display serif plus sans body, at least one specific numeric claim. Suggests lint rules banning purple gradients and large radii. — [dev.to](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)
- Android Experto (Nov 29, 2026, authorship unclear): also lists logo walls, rising counters, blinking status dots, fabricated testimonials and five-star rows, shimmer buttons, marker underlines, glass-on-glass. Says to treat fake proof as a factual problem. Honour `prefers-reduced-motion`. — [Android Experto](https://androidexperto.com/why-ai-websites-look-alike-and-how-to-break-the-pattern/)

### Inferences
- Cross-source frequency: purple/indigo gradient and Inter (5+ sources), three icon cards (3-4), centred hero (3), glassmorphism (4), generic copy (6), uniform fade-in (2). Emoji icons appear in Krebs (emoji nav) only; no other source specifically.
- For Guernsey trades sites the cheapest anti-slop moves are: real local photography, real named reviews, a brand colour taken from the client's van/logo, one chosen display face, plain specific copy ("Gas Safe plumbers in St Peter Port") rather than abstract benefit claims.

### Gaps
- No Reddit or Hacker News comment threads retrieved; only Krebs's HN-based analysis. HN item links appeared in search but I did not read them.
- Several "tells" sources are dev.to/Medium posts; their authors are working developers, not verified senior designers. Medium member-only articles were not readable.
- No source found that specifically addresses small local trades sites versus SaaS; most slop literature is SaaS-focused.

## Q3. Spacing: vertical rhythm, section padding, max-width, line length, type scale

### Takeaway
Only one 2026 source fetched gave concrete values (Blake Crosley), and its section padding (32-64px) is much smaller than the 96-160px often quoted elsewhere. I cannot confirm the 96-160px range from a named human source. NN/g says excess whitespace between sections hurts with scroll-fade effects, especially on mobile.

### Cited Findings
- Blake Crosley (Aug 4, 2026): 4px-based scale (4, 8, 16, 24, 32, 48, 64). Components 16px, cards 24px, sections 32-48px, page-level and hero areas 48-64px. Label-to-input 8px, between fields 24px. — [Blake Crosley](https://blakecrosley.com/zh-Hans/blog/five-spacing-decisions)
- Same source: about 65ch line length; body 16px with line-height 1.5 (up to 1.75 for long-form). — [Blake Crosley](https://blakecrosley.com/zh-Hans/blog/five-spacing-decisions)
- NN/g scroll-fading: reduce whitespace between sections and show part of the next section; big whitespace gaps worsened mobile problems. — [NN/g Scroll Fading 101](https://www.nngroup.com/articles/scroll-fading-101/)
- Kosta Canatselis: "uniform everything" (same padding, radius and card height) is a slop tell; vary size, proximity and weight so the primary element stands out. — [Hey World](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)
- Hero layout fix with a 38rem text column inside a grid (about 608px at 16px). — [dev.to](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)
- NN/g: avoid false floors where minimalism makes the page look finished. — [NN/g](https://www.nngroup.com/articles/scrolling-and-attention/)

### Inferences
- Combined practical rule set (my synthesis): 4/8px scale; vary section padding between sections rather than one constant value; body text 16-18px, line-height 1.5-1.7, measure about 65ch; headline column about 38rem; keep inter-section gaps modest on mobile.
- Blake's 48-64px hero padding vs the commonly cited 96-160px desktop section padding conflict. Both can be reasonable; this needs a decision in the report and testing at 1440px and 390px.

### Gaps
- Refactoring UI, Josh Comeau, Brad Frost: search surfaced only secondary summaries, not primary pages. No type-scale ratio (for example 1.25) from a named source was verified.
- No human source found for "max-width 1100-1280px container".

## Q4. Animation: premium vs gimmicky, durations/easing, scroll reveal, reduced motion, when not to animate

### Takeaway
Human and usability sources converge: short (about 100-300ms), ease-out, functional animation; scroll-fade only sparingly, once, on secondary content, not on mobile; honour reduced-motion; remove decorative motion. NN/g found scroll-triggered text reveals slowed users.

### Cited Findings
- NN/g animation duration: most animations 100-500ms; simple feedback about 100ms; substantial changes 200-300ms; big movements up to 400ms; above 500ms feels like a drag. Ease-out for most, linear looks unnatural. Entrances can be slightly longer than exits. — [NN/g Animation Duration](https://www.nngroup.com/articles/animation-duration/)
- NN/g Scroll Fading 101: over 500ms fade is "too slow"; recommends 100-400ms text fade-in, animating each element only once, only one element type at a time, avoid on mobile, use sparingly, keep faded text concise. Problems: slow fades create an illusion of completeness and users skip past elements. Scrolljacking plus scroll fading was the worst combination. — [NN/g](https://www.nngroup.com/articles/scroll-fading-101/)
- NN/g Scroll Animations: animating main body text made users wait; use scroll-triggered animation for secondary content and only the first time; task-focused sites suit animation less than leisure sites. — [NN/g](https://www.nngroup.com/articles/scroll-animations/)
- NN/g Scrolljacking: most participants were disoriented; avoid on mobile, keep important text out, use only below the fold and for valuable progressive disclosure. — [NN/g](https://www.nngroup.com/articles/scrolljacking-101/)
- Emil Kowalski: keep UI animation generally under 300ms; ease-out for entering/exiting, avoid ease-in; button press scale 0.97; start entering elements at scale 0.9+ not 0; remove animation from high-frequency actions. — [Emil Kowalski](https://emilkowal.ski/ui/7-practical-animation-tips)
- Web Designer Depot (Simon Sterne, Aug 1, 2025): decorative parallax, scroll fades and entrance effects add load and friction; animation over about 300ms is a bounce risk; "Guide, don't perform." — [WDD](https://webdesignerdepot.com/nobody-waits-for-your-fancy-animations-anymore-and-they-never-really-did/)
- Smashing (2021, Respecting Users' Motion Preferences): remove motion-heavy hovers, smooth scrolling, autoplay video and looping background motion for reduced-motion users; keep state feedback ("reduced motion doesn't mean no motion"); write motion inside `prefers-reduced-motion: no-preference`. — [Smashing](https://www.smashingmagazine.com/2021/10/respecting-users-motion-preferences/)
- Slop angle: "everything fades in with the same timing" is a tell (Canatselis); "motion for its own sake" is a trend creatives are tired of (Creative Boom). — [Hey World](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c); [Creative Boom](https://www.creativeboom.com/insight/10-trends-creatives-are-so-over-in-2026/)
- David Bushell, "Death to Scroll Fade" (Mar 2026): I only saw a listing; the argument itself was not read. — [Engineered.at listing](https://engineered.at/articles/death-to-scroll-fade-via-david-bushell)

### Inferences
- Concrete defaults I would propose: hover/press 100-200ms ease-out; menu/modal 200-300ms ease-out; any reveal at most 400ms, once only, translate 8-16px at most (my number), only on images or secondary blocks, never on hero text or body copy; disabled on mobile and under reduced-motion.
- "Max 2 animation types per page" has no named source; treat as a house rule rather than evidence-backed.
- NN/g notes task-focused sites suit animation less; a local trades site is task-focused (call, quote), so lean toward minimal motion.

### Gaps
- No source on easing curve specifics for scroll reveals beyond "ease-out."
- Josh Comeau's animation material not retrieved.

## Q5. Graphics, illustration, icons, real photography vs stock

### Takeaway
Evidence favours real photos of real people and work over stock. Decorative graphics are named as slop (gradient blobs, abstract floating figures, uniform icon cards). Newer NN/g data shows source matters less than perceived authenticity.

### Cited Findings
- CXL (Tommy Walker, 2022, updated Dec 2026) cites NN/g eye-tracking that real-people photos get scrutinised while stock and filler images are typically ignored; a MarketingExperiments test found a real client photo gave 35% more sign-ups than top stock; a VWO case study claimed real mover photos added roughly $10,000 a month. The article gives no test dates, so treat as anecdotal. — [CXL](https://cxl.com/blog/stock-photography-vs-real-photos/)
- NN/g AI-generated images study (77 participants, one fictional consulting homepage): no trust penalty for AI vs stock when source unknown; participants who suspected AI rated the site lower, even when the image was real. Representation and believability mattered most. Check for AI artefacts (text, hands, reflections). Small, single-site study. — [NN/g](https://nngroup.com/articles/ai-generated-images)
- Built In: hero illustrations with abstract shapes or floating figures and gradient blobs are tells. — [Built In](https://builtin.com/articles/ai-design-slop-era)
- UX Collective: add photos or graphics for an "analog" feel, use open-source icons rather than defaults. — [UX Collective](https://uxdesign.cc/how-to-de-slopify-your-designs-4c40c57c1dc9)
- 925 Studios and Krebs: thin-line icons atop identical cards, and emoji nav icons, are tells; replace interchangeable icons with deliberate ones. — [925 Studios](https://www.925studios.co/blog/ai-slop-design-tells); [Krebs](https://www.adriankrebs.ch/blog/design-slop/)
- Android Experto: stock imagery, logo walls, fake testimonials and fallback avatars are tells; use real screenshots and product details. — [Android Experto](https://androidexperto.com/why-ai-websites-look-alike-and-how-to-break-the-pattern/)

### Inferences
- For trades clients: commission or take real photos of the van, team, jobs and local scenery; skip decorative blobs and illustrations unless they carry meaning; use at most one small consistent icon set (or none) rather than icon-topped cards for every service.
- Images "for the sake of it": no source used that exact phrase; the closest is NN/g's finding that stock and filler images are ignored.

### Gaps
- No source on illustration style for local trades specifically.
- The 35% and $10,000 figures are second-hand via CXL with no dates; verify before using in client-facing claims.
- Awwwards, Godly, Land-book write-ups on restraint not found.
