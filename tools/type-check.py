#!/usr/bin/env python3
"""Usage: python3 type-check.py path/to/index.html [more.html ...]
Measures real rendered type and layout at 390, 768 and 1440. Prints PASS/FAIL lines; exit 1 on any FAIL."""
import sys, pathlib
from playwright.sync_api import sync_playwright

JS = r"""
() => {
  const px = el => parseFloat(getComputedStyle(el).fontSize);
  const lh = el => { const l = getComputedStyle(el).lineHeight; return l === 'normal' ? px(el)*1.2 : parseFloat(l); };
  const vis = el => { const b = el.getBoundingClientRect(); const s = getComputedStyle(el); return b.width>0 && b.height>0 && s.visibility!=='hidden' && s.display!=='none'; };
  const h1 = document.querySelector('h1');
  const hb = h1 ? h1.getBoundingClientRect() : null;
  const h2s = [...document.querySelectorAll('h2')].filter(vis);
  const hero = h1 && (h1.closest('section,header') || h1.parentElement);
  const heroP = hero && [...hero.querySelectorAll('p')].filter(vis)[0];
  const small = [];
  document.querySelectorAll('body *').forEach(el => {
    if (!vis(el)) return;
    const own = [...el.childNodes].some(n => n.nodeType===3 && n.textContent.trim().length>2);
    if (own && px(el) < (el.closest('footer') ? 12.5 : 14)) small.push(el.tagName.toLowerCase()+' '+px(el)+'px "'+el.textContent.trim().slice(0,22)+'"');
  });
  const labels = [...document.querySelectorAll('a,button')].filter(el => { const b = el.getBoundingClientRect(); return vis(el) && b.top < innerHeight && b.bottom > 0; })
    .map(el => el.textContent.trim().toLowerCase().replace(/\s+/g,' ')).filter(t => t && t.length < 40);
  const dup = [...new Set(labels.filter((t,i) => labels.indexOf(t) !== i))];
  return {
    h1px: h1 ? px(h1) : 0, h1lines: h1 ? Math.round(hb.height/lh(h1)) : 0, h1bottom: hb ? Math.round(hb.bottom) : 0,
    h2max: h2s.length ? Math.max(...h2s.map(px)) : 0, heroPpx: heroP ? px(heroP) : 0, bodyPx: px(document.body),
    overflow: document.documentElement.scrollWidth - innerWidth, small: small.slice(0,4), dup
  };
}
"""

files = sys.argv[1:]
if not files:
    print(__doc__); sys.exit(2)
fails = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in files:
        url = pathlib.Path(f).resolve().as_uri()
        for w, h in [(390, 844), (768, 1024), (1440, 900)]:
            pg = b.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce')
            pg.goto(url, wait_until='load')
            pg.evaluate('document.fonts.ready')
            r = pg.evaluate(JS)
            bad, mob, desk = [], w < 600, w >= 1100
            if mob and not 34 <= r['h1px'] <= 52: bad.append(f"h1 {r['h1px']}px at 390 (want 34-52)")
            if desk and not 48 <= r['h1px'] <= 88: bad.append(f"h1 {r['h1px']}px at 1440 (want 48-88)")
            if r['h1lines'] > (5 if mob else 3): bad.append(f"h1 wraps to {r['h1lines']} lines")
            if desk and r['h1px'] > r['bodyPx'] * 4.6: bad.append(f"h1 is {r['h1px']/r['bodyPx']:.1f}x body (want <= 4.6x)")
            if r['heroPpx'] and not 16 <= r['heroPpx'] <= 22: bad.append(f"hero paragraph {r['heroPpx']}px (want 16-22)")
            if r['h2max'] > 56: bad.append(f"h2 up to {r['h2max']}px (want <= 56)")
            if r['h2max'] and r['h1px'] and r['h2max'] >= r['h1px']: bad.append('an h2 is as big as the h1')
            if r['bodyPx'] < 16: bad.append(f"body {r['bodyPx']}px (want >= 16)")
            if r['overflow'] > 1: bad.append(f"horizontal overflow {r['overflow']}px")
            if r['small']: bad.append('text too small (under 14px, footer 12.5px): ' + ' | '.join(r['small']))
            if r['dup']: bad.append('same button/link twice on first screen: ' + ', '.join(r['dup']))
            if mob and r['h1bottom'] > h: bad.append(f"h1 ends below the first screen ({r['h1bottom']} > {h})")
            if bad:
                fails += 1; print(f"FAIL {f} @{w}: " + '; '.join(bad))
            else:
                print(f"PASS {f} @{w} (h1 {r['h1px']:.0f}px, {r['h1lines']} lines)")
            pg.close()
    b.close()
sys.exit(1 if fails else 0)
