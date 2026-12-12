# Local-business functional blocks: hours, map, contact, schema

These are the parts of a small-business site that earn money. They are plain text and plain links first, enhancement second. Sourced findings are marked **[S]**; code here was written for this repo and run through the checks at the bottom.

## What visitors need (and what to put first)

- Phone, address and hours visible without hunting; phone is the most preferred contact route. Out-of-date contact details put off about half of consumers (BrightLocal 2019, 500 US consumers, so directional only). [S]
- NN/g: list phone, email and address openly; never replace them with a form or chat; keep any form to 3 to 5 fields; state hours and expected response time. [S]
- Whitespark: short statement with the place in it, service-area text, real prices or ranges, holiday and after-hours detail. [S]
- Text menus, not PDF menus (NCASS, UK hospitality body). [S]
- Hours and phone must match their Google Business Profile. Contradictions are exactly what the survey says people punish.

## Phone and messaging

- `tel:` links with the international form: `<a href="tel:+447781000000">Call 07781 000000</a>`. Show the number as text too.
- A sticky bottom bar on mobile with Call (and Quote/Book). Call is also in the header on every page.
- WhatsApp click-to-chat: `https://wa.me/447781000000` (international number, no plus, no leading zero). Optional `?text=` with URL-encoded text. [S: WhatsApp FAQ]
- Only list WhatsApp if the pack says they use it.

## Opening hours

Show a plain list (day, times). Closed days say "Closed". Put real caveats in plain words ("Last entry an hour before closing") as upclimbing.gg does.

Optional "Open now" line: only when the hours in the pack are clear and regular. Guernsey is on UK time (Europe/London rules). The snippet below uses `Intl.DateTimeFormat` for the weekday and the time rather than parsing a locale string.

```html
<ul id="hours" data-tz="Europe/London">
  <li data-day="1" data-open="09:00" data-close="17:30">Monday <span>9am to 5:30pm</span></li>
  <li data-day="2" data-open="09:00" data-close="17:30">Tuesday <span>9am to 5:30pm</span></li>
  <!-- ... days 3 to 6; data-day 0 is Sunday; a closed day has no data-open -->
  <li data-day="0">Sunday <span>Closed</span></li>
</ul>
<p id="open-now" hidden></p>
<script>
(() => {
  const list = document.getElementById('hours'), out = document.getElementById('open-now');
  if (!list || !out) return;
  const tz = list.dataset.tz || 'Europe/London';
  const parts = new Intl.DateTimeFormat('en-GB', { timeZone: tz, weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
  const get = t => parts.find(p => p.type === t).value;
  const day = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[get('weekday')];
  const now = (+get('hour') % 24) * 60 + +get('minute');
  const mins = s => { const [h, m] = s.split(':'); return +h * 60 + +m; };
  const row = list.querySelector(`[data-day="${day}"]`);
  const isOpen = row && row.dataset.open && now >= mins(row.dataset.open) && now < mins(row.dataset.close);
  list.querySelectorAll('li').forEach(li => li.removeAttribute('aria-current'));
  if (row) row.setAttribute('aria-current', 'date');
  out.textContent = isOpen ? `Open now, until ${row.dataset.close}` : 'Closed at the moment';
  out.hidden = false;
})();
</script>
```

It does not know about bank holidays or special hours. If the business posts changes, put a plain sentence above the list and do not claim "Open now" when unsure. Style `[aria-current]` as the highlighted row.

## Maps

Default: **text address plus a directions link.** Cheap, fast, private, and what upclimbing.gg does.

```html
<address>12 High Street, St Peter Port, Guernsey GY1 1AA</address>
<a href="https://www.google.com/maps/search/?api=1&query=12%20High%20Street%2C%20St%20Peter%20Port%2C%20Guernsey%20GY1%201AA">Get directions</a>
```
The `api=1` Google Maps URLs form is documented. [S] URL-encode the address from the pack. If the pack has no address (mobile trades, home-based), show the area covered in text instead of a map.

Optional embedded map (tier M/L when the visitor will actually be finding a shop or venue): **click to load**, so nothing is fetched from Google until the visitor asks, which keeps the page fast and private.

```html
<div id="map" class="map-box" data-src="https://maps.google.com/maps?q=12%20High%20Street%2C%20St%20Peter%20Port%2C%20Guernsey&output=embed">
  <button type="button" id="load-map">Show map</button>
</div>
<script>
document.getElementById('load-map')?.addEventListener('click', e => {
  const box = document.getElementById('map');
  const f = document.createElement('iframe');
  f.src = box.dataset.src; f.loading = 'lazy'; f.referrerPolicy = 'no-referrer-when-downgrade';
  f.title = 'Map showing the location'; f.style.cssText = 'width:100%;height:100%;border:0';
  box.replaceChildren(f);
});
</script>
```
The keyless `?q=...&output=embed` form is widely used but is not the officially documented Embed API (which needs a key); the directions link above is the fallback and always stays. OpenStreetMap's tile servers have no SLA, require visible attribution and may block heavy use, so only use OSM embeds for light traffic. [S: OSMF tile policy]

## Contact form

- A form is in addition to phone and email, never instead. 3 to 5 fields: name, phone, optional email, service (select), message.
- Draft sites post to formsubmit.co as in the routine. For finished sites, alternatives with free tiers (Dec 2026): Web3Forms 250 submissions a month with hCaptcha; Formspree 50 a month. [S]
- Show a clear success state and a thanks page.

## Structured data (JSON-LD)

Google requires `name` and `address` for LocalBusiness and recommends `geo`, `openingHoursSpecification`, `telephone`, `priceRange`. Do not mark up the business's own reviews with `aggregateRating`. [S: Google Search Central] Use the most specific subtype (Plumber, Electrician, Restaurant, HairSalon...), facts from the pack only, `sameAs` the Facebook page.

```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "name": "Business name",
  "telephone": "+447781000000",
  "url": "https://example.com/",
  "address": { "@type": "PostalAddress", "streetAddress": "12 High Street", "addressLocality": "St Peter Port", "addressCountry": "GG" },
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "17:30" }
  ],
  "sameAs": ["https://www.facebook.com/example"]
}
```
Omit any property the pack does not support. Validate with Google's Rich Results Test when the site goes live.

## Checks for this guide's code
The open-now logic was run in Node against fixed dates (Monday 09:30 in summer time open, 17:30 sharp closed, Sunday closed, winter and summer offsets). The map and JSON-LD snippets were not run in a browser, so check them once on a real build.
