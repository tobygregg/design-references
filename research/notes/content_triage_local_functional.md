# Content triage and functional local-business elements (Facebook page to static site)

Research status: partial. About 20 tool calls; several planned sources were not fetched or returned nothing. Gaps are listed per section. Code snippets marked UNVERIFIED were not checked against official docs in this session.

## 1. Content triage (what goes on the site, what stays on Facebook)

### Takeaway
Evidence found supports: put on the site the facts people use to decide (contact, hours, prices, services, real photos); skip decorative filler. I found no designer or Reddit sources on the "client sends Facebook page" workflow, so the triage rule set below is mostly inference from NN/g and BrightLocal.

### Cited Findings
- NN/g: users "pay attention to information-carrying images" and ignore purely decorative ones; generic stock people were ignored while real team portraits drew attention — [NN/g Not All Images Are the Same](https://www.nngroup.com/articles/photos-as-web-content/)
- NN/g: users examine close-ups they choose to open; enlargement should be "at least twice as big" as the thumbnail — [NN/g](https://www.nngroup.com/articles/photos-as-web-content/)
- BrightLocal (500 US consumers, published May 2019, page modified Oct 2025): 56% expect a business website to have the most accurate contact info; 49% visit sites to find contact details — [BrightLocal](https://brightlocal.com/research/local-business-websites/)
- Same survey: 50% deterred by out-of-date contact info; deterrents also include typos, out-of-date pricing, lack of prices; 29% deterred by no images — [BrightLocal](https://brightlocal.com/research/local-business-websites/)
- Same survey: 76% check a business website at least half the time when choosing a local business — [BrightLocal](https://brightlocal.com/research/local-business-websites/)
- AI-copy pattern list from a company style guide: replace "leverage, utilize, robust, seamless, holistic, cutting-edge, transformative, elevate, empower, delve, crucial, pivotal, comprehensive, streamline" — [Dynatrace style guide](https://styleguide.dynatrace.com/docs/best-practices/remove-ai-writing-patterns-from-content)
- Same guide: avoid padded triplets ("fast, reliable, and scalable"), filler openers ("Certainly," "Great question"), hollow openers ("In today's fast-paced world"), vague intensifiers with no figure, and claims too neutral to distinguish you from a competitor — [Dynatrace style guide](https://styleguide.dynatrace.com/docs/best-practices/remove-ai-writing-patterns-from-content)
- Search results surfaced other human-written AI-phrase lists not fetched (Content Beta, Bill Hartzer, Inc.) — [Content Beta](https://www.contentbeta.com/blog/list-of-words-overused-by-ai/); [Inc.](https://www.inc.com/joe-procopio/everyone-sees-the-ai-slop-on-your-website/91439980)

### Inferences
- Keep: services, prices (BrightLocal shows missing/outdated prices deter), hours, contact, service area, real photos of work/premises/team, a few genuine testimonials (text quoted with name permission).
- Drop: follower/review counts (not decision facts, go stale), old promos, event and giveaway posts (time-bound, stale), Facebook memes and shared content.
- Photos: choose images that carry information (the work, the van, the shopfront, the people). NN/g supports skipping decorative stock. "How many" has no source; a practical guess is a hero plus 6-12 gallery images, unsourced.
- Tiny-business structure: one page with anchored sections (services, prices, about, gallery, contact/hours/map) is a reasonable default; no source found on the right page count.
- The 29% "no images" deterrent suggests do not go image-free either; real beats stock.
- Copy: write specifics (prices, areas, years, materials) which directly counters the "vague intensifier" and "too neutral" patterns above.

### Gaps
- No designer, copywriter or Reddit (r/webdev, r/web_design, r/smallbusiness) source found on the Facebook-to-website workflow; search returned only Fiverr/freelancer listings.
- No sourced guidance on photo count, cropping, or section/page count for tiny businesses.
- No Whitespark study fetched. Google guidance on minimum site content not fetched.
- BrightLocal survey is US consumers, dated 2019; applicability to Guernsey is unverified.

## 2. Opening hours: UI and schema

### Takeaway
Google documents LocalBusiness JSON-LD with openingHoursSpecification (opens/closes as time strings, validFrom/validThrough for seasonal closures). UI best practice (today highlighted, open-now) was not found in a cited source; code below is my own.

### Cited Findings
- Required LocalBusiness properties: `address` and `name`; recommended include `geo`, `openingHoursSpecification`, `telephone`, `url`, `priceRange` — [Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- `aggregateRating` and `review` are "only recommended for sites that capture reviews about other local businesses" (so do not mark up the business's own reviews) — [Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- openingHoursSpecification fields: `dayOfWeek`, `opens`, `closes` (documented as hh:mm:ss, though examples use hh:mm), `validFrom`, `validThrough` (YYYY-MM-DD); array or single object OK — [Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- Closed all day / seasonal closure example: `opens` and `closes` both "00:00" with validFrom/validThrough — [Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- schema.org examples show dayOfWeek as URLs like https://schema.org/Monday and times like "09:00:00" — [schema.org](https://schema.org/openingHoursSpecification)
- Google Business Profile: list regular customer-facing hours; use special hours for holidays; appointment-only or variable businesses should not list hours — [Google Business Profile Help](https://support.google.com/business/answer/3038177)
- BrightLocal: 50% deterred by out-of-date contact info, so hours on site must match GBP — [BrightLocal](https://brightlocal.com/research/local-business-websites/)

### Inferences (code is mine, UNVERIFIED beyond the field names above)
JSON-LD (UK, GBP):
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Example Plumbing Ltd",
  "url": "https://example.gg/",
  "telephone": "+441481000000",
  "priceRange": "££",
  "address": {"@type":"PostalAddress","streetAddress":"1 High Street","addressLocality":"St Peter Port","postalCode":"GY1 1AA","addressCountry":"GG"},
  "geo": {"@type":"GeoCoordinates","latitude":49.4560,"longitude":-2.5360},
  "openingHoursSpecification": [
    {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"},
    {"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"12:00"},
    {"@type":"OpeningHoursSpecification","opens":"00:00","closes":"00:00","validFrom":"2026-12-25","validThrough":"2026-12-26"}
  ]
}
</script>
```
(Coordinates and postcode are placeholders. Guernsey is a Crown Dependency; "GG" is its ISO country code, but check Google's handling.)

Open-now JS (static page; hours in a data table; uses Europe/London zone which Guernsey follows):
```html
<ul id="hours"><!-- <li data-day="1">...</li> per day; 0=Sun --></ul>
<p id="status"></p>
<script>
const H = {1:[8,17],2:[8,17],3:[8,17],4:[8,17],5:[8,17],6:[9,12]}; // 0 = closed/absent
const now = new Date(new Date().toLocaleString("en-GB",{timeZone:"Europe/London"}));
const d = now.getDay(), t = now.getHours()+now.getMinutes()/60;
document.querySelector('[data-day="'+d+'"]')?.classList.add("font-bold");
const h = H[d];
document.getElementById("status").textContent = (h && t>=h[0] && t<h[1]) ? "Open now" : "Closed now";
</script>
```
Caveat: parsing a toLocaleString output with `new Date()` is a known-fragile trick; `Intl.DateTimeFormat` with `formatToParts` is safer. Keep a manual "special hours" list (bank holidays) with date overrides; a static site must be edited when hours change.
- 24h vs 12h: UK audiences usually read both; no source found. Pick one and be consistent with GBP.

### Gaps
- No source for UI best practice (highlight today, open-now indicator, special hours display) or 24h vs 12h in UK.
- Code not tested in a browser. Not validated with Google's Rich Results Test.
- Guernsey bank holidays list not researched.

## 3. Maps on a static site

### Takeaway
Cheapest and most privacy-friendly: static link or click-to-load. OSM's public tile servers allow use but with limits (attribution, referrer, no SLA); Google Maps Embed API is free but needs a key. I could not retrieve official Leaflet snippets.

### Cited Findings
- OSM tile policy: tile servers are donation-funded with limited capacity; heavy use may be blocked without notice, no SLA — [OSMF Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/)
- Attribution (e.g. "© OpenStreetMap contributors") must be clearly visible on the map, typically bottom-right — [OSMF](https://operations.osmfoundation.org/policies/tiles/)
- Web apps must send a valid HTTP Referer and not set a Referrer-Policy that blocks it; HTTPS tile URL required; no no-cache headers; no prefetching or bulk download — [OSMF](https://operations.osmfoundation.org/policies/tiles/)
- Policy points to other hosted OSM tile providers, commercial providers, self-hosting or vector tiles as alternatives — [OSMF](https://operations.osmfoundation.org/policies/tiles/)
- Google Maps Embed API: "All Maps Embed API requests are available at no charge with unlimited usage"; example iframe needs `key=API_KEY` — [Google Maps Embed docs](https://developers.google.com/maps/documentation/embed/get-started)
- Google's example iframe uses `loading="lazy"` and `referrerpolicy="strict-origin-when-cross-origin"` — [Google Maps Embed docs](https://developers.google.com/maps/documentation/embed/get-started)
- Google Maps URLs: search `https://www.google.com/maps/search/?api=1&query=...`; directions `https://www.google.com/maps/dir/?api=1&destination=...&travelmode=driving`; `api=1` required, spaces as `%20` or `+`, 2,048-char limit — [Google Maps URLs docs](https://developers.google.com/maps/documentation/urls/get-started)

### Inferences
Option A (recommended for tiny sites): no map JS, just a link, verified format:
```html
<a href="https://www.google.com/maps/dir/?api=1&destination=1+High+Street%2C+St+Peter+Port%2C+GY1+1AA">Get directions</a>
```
Option B: click-to-load iframe (consent-friendly): show a button; on click inject the iframe from Google's embed or openstreetmap.org/export/embed.html (the OSM embed URL format was not verified here). Google's key-based iframe from the docs above is the verified form.
Option C: Leaflet + OSM tiles. Typical pattern (UNVERIFIED, from memory; check leafletjs.com for the current version and SRI hashes):
```js
const map = L.map('map').setView([49.456,-2.536], 16);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}).addTo(map);
L.marker([49.456,-2.536]).addTo(map);
```
Low-traffic local sites are within OSM's spirit but have no SLA; a hosted provider is the policy's stated fallback.
- A `geo:` link is not covered by any source I fetched; desktop support is poor in my understanding (unverified).
- MapLibre, Carto tiles terms, cookie/consent trade-offs for Google embeds: not researched.

### Gaps
- Leaflet quick-start and install pages failed to fetch (redirect stubs/client errors); no verified CDN version or integrity hash.
- OSM `export/embed.html` iframe format, MapLibre, Carto terms, `geo:` URI behaviour, UK GDPR/PECR consent for Google embeds: not retrieved.

## 4. Contact patterns and form backends

### Takeaway
NN/g says show phone and email openly; forms are a supplement with 3-5 fields. For static hosting, Web3Forms (250/month free) and Formspree (50/month free) are viable; Cloudflare Workers free tier (100k req/day) works for a custom handler.

### Cited Findings
- NN/g: list phone number and email, not only a form or address; "Never hide, remove, or replace contact information" in favour of chat or forms — [NN/g Contact Us pages](https://www.nngroup.com/articles/contact-us-pages/)
- NN/g: if you include a form, keep it to 3-5 fields; state hours and expected response windows; link "Contact Us" in main nav and footer — [NN/g](https://www.nngroup.com/articles/contact-us-pages/)
- WhatsApp click-to-chat: `https://wa.me/<number>` with full international number, no zeros, brackets or dashes; prefilled text via `?text=` URL-encoded — [WhatsApp FAQ](https://www.whatsapp.com/faq/en/general/26000030)
- Web3Forms free plan: 250 submissions/month, unlimited forms, hCaptcha and advanced spam protection included; Restrict to Domains, Turnstile, reCAPTCHA and file uploads not on free — [Web3Forms pricing](https://web3forms.com/pricing)
- Formspree free plan: 50 submissions/month, unlimited forms, 30-day dashboard archive, restrict-to-domain and reCAPTCHA included, no file uploads, no custom thank-you page — [Formspree plans](https://formspree.io/plans)
- Cloudflare Workers Free: 100,000 requests/day, 10 ms CPU per invocation — [Cloudflare docs](https://developers.cloudflare.com/workers/platform/pricing/)
- BrightLocal: 56% expect the business website to have the most accurate contact information — [BrightLocal](https://brightlocal.com/research/local-business-websites/)

### Inferences
- Guernsey number to WhatsApp: +44 1481 123456 becomes `https://wa.me/441481123456` (drop the leading 0 and plus). Mobile +44 7781/7839/7911 prefixes are Guernsey ranges; unsourced. Tap-to-call: `<a href="tel:+441481123456">` (standard HTML; not sourced here).
- Web3Forms 250 vs Formspree 50 monthly cap favours Web3Forms for a trade site; the Web3Forms docs page ("docs.web3forms.com") was not fetched for the endpoint/snippet.
- Fewer fields (name, contact, message) fit NN/g's 3-5 guidance; the fields-vs-conversion statistic was not found.

### Gaps
- No sourced conversion data on field count.
- Web3Forms and Formspree snippets, Cloudflare Turnstile and Worker form-handler example not fetched.
- Whitespark NAP consistency study and Google Business Profile website-linking guidance not fetched. Pricing dates: pages show retrieval dates Dec 2026 but plan limits can change.

## 5. Facebook-sourced pitfalls

### Takeaway
No sources found.

### Cited Findings
- None.

### Inferences
- Photos downloaded from Facebook are usually recompressed and resized; request originals from the client. Hotlinking Facebook CDN URLs is unreliable (links expire); host copies on the site. Confirm the client owns or has permission for images (photographer, customers, stock). Duplicate content between Facebook and site is low-risk SEO-wise but unsourced. All of this is my own reasoning, not researched.

### Gaps
- Whole section unresearched: image resolution, CDN URL expiry, Meta terms on reuse, permissions/copyright, duplicate content.
