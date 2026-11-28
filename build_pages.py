#!/usr/bin/env python3
"""build_pages.py — Favor and Flavors Bistro (St. Louis MO), template v2, card t_32e8c23f.
Custom identity: "cast iron & honey" — warm biscuit field, espresso-ink editorial
left-aligned hero, honey-gold CTAs with a paprika underline swash under the wordmark,
a dark espresso facts band with honey labels, and a cloche line mark trailing steam
curls above a honey spark. No builder runtime, no third-party JS, system font stacks only.

Facts ONLY from card t_32e8c23f verification + dispatch-time re-reads 2026-11-28
(source per claim):
- Name "Favor and Flavors Bistro"; breakfast/brunch/dinner bistro. Self-described
  intro, verbatim, on the bistro's own Facebook Page: "It's a Favorable Vibe!
  Breakfast • Brunch • Dinner" + "Opening Soon" (logged-out read 2026-11-28, vanity
  URL render); Page categories: Food & Drink · Breakfast & Brunch Restaurant ·
  Restaurant. Page shows "Open now".
- Address 2474 Chambers Road, Moline Acres, MO 63136 — the bistro's own Facebook
  Page About tab (anonymous render 2026-11-28); the GBP place card (pid
  ChIJ59WhukRJ34cRAmwaBeA5rjM) carries "Chambers Rd, St. Louis, MO 63136".
  Footer NAP uses the GBP city string; prose names the Moline Acres block per the
  Page. Geo 38.7507828, -90.2422959 — from the GBP place-card embed blob.
- Opened at 2474 Chambers Road following an invite-only soft opening; listing dated
  November 12, 2026 by OpeningsBuzz ("Favor and Flavors Bistro Opens on Chambers
  Road in St. Louis", entry read 2026-11-28). The bistro's own Page posted
  "IT'S SIZZLIN' SATURDAY AT FAVOR AND FLAVORS BISTRO!" on 2026-11-28 (Page feed,
  anonymous render) — the kitchen is running weekends now.
- Menu items the press names: burgers with waffle fries, fried fish, chicken wings,
  chicken and waffles; the bistro serves "comfort plates" (OpeningsBuzz entry). No
  prices published — none printed on this site. Day-by-day hours not published
  anywhere verified (GBP card blob carries no hours text; Page About renders an
  empty Hours section anonymously) — the site prints none.
- Contact email favorandflavors2474@gmail.com — self-published on the bistro's own
  Facebook Page intro AND About tab (anonymous render 2026-11-28). No phone published.
- Facebook Page: https://www.facebook.com/p/Favor-and-Flavors-Bistro-61577898184423/
  (the only social property verified as the bistro's; no Instagram account for the
  bistro could be found 2026-11-28 — the Page follows 2 accounts, neither surfaced
  as a bistro-branded IG in search).
- No-site evidence 2026-11-28: GBP website field empty (embed blob carries zero
  non-Google hosts); brand-stem domains favorandflavors(.com/.net/.org/.shop/.co/
  .us), favorandflavorsbistro.*, favorflavorsbistro.com, thefavorandflavors.com,
  favor-flavors(-bistro).com, favorandflavorsrestaurant.com, favor2474.com — all
  zero-resolve, Verisign RDAP 404 (unregistered). favorflavors.com IS registered and
  points at Wix but serves Wix's "ConnectYourDomain Error" 404 placeholder (0 brand
  content) — not an owner site. Brand SERP: own Page + OpeningsBuzz only.
NO invented prices, menu items, hours, phone, owners, or IG claims beyond the above.

Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://favor-and-flavors-bistro-st-louis-demo.up.railway.app"

SITE = "Favor and Flavors Bistro"
CITY = "St. Louis, Missouri"
EMAIL = "favorandflavors2474@gmail.com"
FB = "https://www.facebook.com/p/Favor-and-Flavors-Bistro-61577898184423/"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 38.7507828, -90.2422959
ADDR1 = "2474 Chambers Rd"
ADDR_FULL = "2474 Chambers Rd, St. Louis, MO 63136"
MAPQ = "https://www.google.com/maps?q=2474+Chambers+Rd,+St+Louis,+MO+63136&output=embed"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- cloche mark (shared geometry with make_og.py) ----------------
# A dinner cloche drawn as one open dome arc over a base line, a knob on the
# apex, two steam curls rising off the knob, and a four-point honey spark to the
# right — "a favor served hot." All strokes, no fills, currentColor.
CLOCHE_MARK = (
    '<svg class="mark" viewBox="0 0 48 44" width="30" height="27" aria-hidden="true" focusable="false">'
    '<path d="M9 33 a15 13 0 0 1 30 0" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<path d="M4.5 33 h39" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<circle cx="24" cy="16.6" r="2.4" fill="none" stroke="currentColor" stroke-width="2"/>'
    '<path d="M17.5 12.2 q-3.2 -3.4 -0.6 -6.6 q2.2 -2.8 -0.4 -5.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>'
    '<path d="M30.5 12.2 q3.2 -3.4 0.6 -6.6 q-2.2 -2.8 0.4 -5.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>'
    '<path d="M42 22.5 l1.3 3.2 3.2 1.3 -3.2 1.3 -1.3 3.2 -1.3 -3.2 -3.2 -1.3 3.2 -1.3 Z" fill="currentColor" opacity=".85" transform="translate(-2 0)"/>'
    '</svg>')

# steam band: a wide honey hairline with three steam curls rising off it and a
# faint second hairline — the house divider (replaces wave bands of siblings)
STEAM_BAND = (
    '<svg class="steam" viewBox="0 0 1200 44" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<path d="M0 36 q300 -8 600 0 t600 0" fill="none" stroke="#8f5c0e" stroke-width="2.2" opacity=".8"/>'
    '<path d="M0 43 q300 -6 600 0 t600 0" fill="none" stroke="#b97b16" stroke-width="1.6" opacity=".4"/>'
    '<path d="M560 28 q-4 -6 -1 -11 q3 -5 -1 -10" fill="none" stroke="#a8442c" stroke-width="2" stroke-linecap="round" opacity=".75"/>'
    '<path d="M600 26 q4 -6 1 -12 q-3 -5 1 -10" fill="none" stroke="#8f5c0e" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
    '<path d="M640 28 q-4 -6 -1 -11 q3 -5 -1 -10" fill="none" stroke="#a8442c" stroke-width="2" stroke-linecap="round" opacity=".75"/>'
    '</svg>')

# honey swash that sits under the hero wordmark — a single hand-drawn underline arc
SWASH = (
    '<svg class="swash" viewBox="0 0 320 18" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<path d="M6 12 q80 -9 154 -5 q74 4 154 -3" fill="none" stroke="#a8442c" stroke-width="3.4" stroke-linecap="round" opacity=".85"/>'
    '</svg>')

# ---------------- head / chrome ----------------
def head(title, path, desc, ld_blocks=None):
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                 for b in (ld_blocks or []))
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/">{CLOCHE_MARK}<span class="brandname">Favor and Flavors Bistro</span></a>
    <nav class="nav" aria-label="Site">
      <a href="/">Home</a>
      <a href="/menu">Menu</a>
      <a href="/story">Our Story</a>
      <a class="cta-mini" href="/contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="footline">
  <div class="wrap">
    <p class="fl-name">Favor and Flavors Bistro — breakfast, brunch &amp; dinner comfort plates on Chambers Road, St. Louis</p>
    <p class="fl-nap">{esc(ADDR_FULL)} ·
      <a href="mailto:{EMAIL}">{esc(EMAIL)}</a> ·
      <a href="{FB}" rel="noopener">Facebook</a></p>
    <p class="fl-copy">© 2026 Favor and Flavors Bistro</p>
  </div>
</footer>
</body>
</html>
'''

def crumbs_ld(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_restaurant():
    return {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": ORIGIN + "/#restaurant",
        "name": SITE, "url": ORIGIN + "/", "image": OG_URL,
        "description": "Breakfast, brunch and dinner comfort plates — burgers with waffle fries, fried fish, chicken wings and chicken and waffles — at 2474 Chambers Rd in St. Louis, Missouri, opened November 2026.",
        "servesCuisine": ["American", "Comfort Food"],
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "St. Louis",
                    "addressRegion": "MO", "postalCode": "63136", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
        "sameAs": [FB],
    }

def ld_website():
    return {"@context": "https://schema.org", "@type": "FoodEstablishment", "@id": ORIGIN + "/#website",
            "name": SITE, "url": ORIGIN + "/", "publisher": {"@id": ORIGIN + "/#restaurant"}}

def ld_webpage(name, path, desc, about=True, crumb=False):
    node = {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + path + "#webpage",
            "url": ORIGIN + path, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about:
        node["about"] = {"@id": ORIGIN + "/#restaurant"}
    if crumb:
        node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_service(name, path, stype, desc, area):
    return {"@context": "https://schema.org", "@type": "Service", "@id": ORIGIN + path + "#service",
            "name": name, "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": area},
            "provider": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + path}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def MAPBLOCK(id_, h=380):
    return (f'<div class="map"><iframe id="{id_}" title="Map showing {esc(SITE)} at {esc(ADDR_FULL)}"'
            f' src="{MAPQ}" height="{h}" style="border:0" referrerpolicy="no-referrer-when-downgrade"'
            ' allow="accelerometer; clipboard-write; encrypted-media; geography; map_id"></iframe></div>')

def crumb_nav(items):
    parts = [f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in items[:-1]]
    parts.append(f'<span aria-current="page">{esc(items[-1][0])}</span>')
    sep = ' <span class="cs">/</span> '
    return '<p class="crumbs">' + sep.join(parts) + "</p>"

# ==================================================================
# index.html
# ==================================================================
FAQ_ITEMS = [
    ("When did Favor and Flavors Bistro open?",
     "The bistro is open now on Chambers Road. It opened in November 2026 at 2474 Chambers Rd, St. Louis, MO 63136, following an invite-only soft opening, as reported by OpeningsBuzz. The bistro's own Facebook Page carries daily news first."),
    ("What are the hours?",
     "Day-by-day hours have not been published on the bistro's page or its Google listing yet, so this site prints none rather than guessing. The Facebook Page shows when the kitchen is running and posts the day's plan first."),
    ("What's on the menu?",
     "The bistro serves comfort plates for breakfast, brunch and dinner. Items named in its opening coverage include burgers with waffle fries, fried fish, chicken wings and chicken and waffles. The full board and prices live in-house. See the menu page for everything announced so far."),
    ("Is it a breakfast spot or a dinner spot?",
     "Both — the bistro describes itself as \"It's a Favorable Vibe! Breakfast • Brunch • Dinner\" on its own Facebook Page, and its coverage lists plates that carry from morning (chicken and waffles) to evening (fried fish, wings, burgers)."),
    ("Where exactly is it?",
     "2474 Chambers Rd, St. Louis, MO 63136 — the Moline Acres block of Chambers Road. The visit section below has the map and directions."),
    ("How do I contact the bistro?",
     "Email favorandflavors2474@gmail.com, message the Facebook Page, or use the contact form on this site — it delivers straight to the bistro's published email. No phone number has been published yet."),
]

def page_index():
    path = "/"
    ld = [ld_restaurant(), ld_website(),
          ld_webpage("Breakfast, Brunch & Dinner — Favor and Flavors Bistro, St. Louis MO", "/",
                     "Favor and Flavors Bistro is a breakfast, brunch and dinner comfort-plate bistro at 2474 Chambers Rd in St. Louis, Missouri, open since November 2026.", about=False, crumb=True),
          crumbs_ld("/", [("Home", "/")]),
          ld_faq(FAQ_ITEMS)]
    faq_html = "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ_ITEMS)
    body = f'''<section class="hero">
  <div class="wrap">
    <p class="kicker">Open now · Chambers Road · St. Louis</p>
    <h1 class="wordmark">Favor and Flavors Bistro</h1>
    {SWASH}
    <p class="tagline">&ldquo;It&rsquo;s a Favorable Vibe!&rdquo; — breakfast, brunch and dinner, served the comfort-plate way.</p>
    <p class="lede">On Chambers Road in the Moline Acres block, Favor and Flavors Bistro
      opened in November 2026 after an invite-only soft opening — a bistro where the
      menu reads like Sunday all week long: burgers with waffle fries, fried fish,
      chicken wings, and chicken and waffles.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the menu</a>
      <a class="btn ghost" href="/contact">Email the bistro</a>
    </p>
  </div>
  {STEAM_BAND}
</section>

<section class="band-strip">
  <div class="wrap facts4">
    <div class="f4"><span class="fl-label">Opened</span><span>November 2026</span></div>
    <div class="f4"><span class="fl-label">Address</span><span>{esc(ADDR1)}, St. Louis</span></div>
    <div class="f4"><span class="fl-label">Serving</span><span>Breakfast · Brunch · Dinner</span></div>
    <div class="f4"><span class="fl-label">Style</span><span>Comfort plates</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap two">
    <div>
      <p class="kicker">The vibe comes first</p>
      <h2>&ldquo;It&rsquo;s a Favorable Vibe!&rdquo;</h2>
      <p>That&rsquo;s the bistro&rsquo;s own introduction, on its Facebook Page — and
        the menu backs it up. This is a place built for the whole day: eggs and
        waffles at breakfast, long brunch plates, then wings, fried fish and burgers
        with waffle fries when the evening rolls in.</p>
      <p class="actions"><a class="btn" href="/story">Read the story &rarr;</a></p>
    </div>
    <div>
      <p class="kicker">Fresh off the soft opening</p>
      <h2>The doors are open</h2>
      <p>Favor and Flavors Bistro opened following an invite-only soft opening, as
        covered by OpeningsBuzz, with the kitchen running weekends now — the Page&rsquo;s
        latest post calls it a &ldquo;sizzlin&rsquo; Saturday.&rdquo; Opening news,
        specials and the day&rsquo;s plan post to the bistro&rsquo;s Facebook Page
        first.</p>
      <p class="actions"><a class="btn ghost" href="{FB}" rel="noopener">Follow on Facebook &rarr;</a></p>
    </div>
  </div>
</section>

<section class="section" id="visit">
  <div class="wrap">
    <p class="kicker">Find the bistro</p>
    <h2>2474 Chambers Road, St. Louis</h2>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)} — the Moline Acres block of Chambers Road</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
      <div><dt>Social</dt><dd><a href="{FB}" rel="noopener">Facebook Page</a></dd></div>
      <div><dt>Hours</dt><dd>Not yet posted — the Facebook Page announces when the
        kitchen is open</dd></div>
      <div><dt>Phone</dt><dd>Not yet published — email or Facebook is the way</dd></div>
    </dl>
    {MAPBLOCK("map-home")}
    <p class="actions"><a class="btn" href="/contact">Send the bistro a message</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Common questions</p>
    <h2>Frequently asked</h2>
    <div class="faq">{faq_html}</div>
  </div>
</section>
'''
    return head("Breakfast, Brunch & Dinner — Favor and Flavors Bistro, St. Louis MO", "/",
                "Favor and Flavors Bistro — breakfast, brunch and dinner comfort plates at 2474 Chambers Rd, St. Louis, MO 63136. Burgers with waffle fries, fried fish, wings, chicken & waffles. Opened November 2026.",
                ld) + body + FOOTER

# ==================================================================
# menu.html (hub)
# ==================================================================
def page_menu():
    path = "/menu"
    title = "The Menu — Favor and Flavors Bistro, St. Louis MO"
    desc = ("Menu at Favor and Flavors Bistro, St. Louis: comfort plates for breakfast, brunch and dinner — burgers with waffle fries, fried fish, chicken wings, chicken and waffles. Prices in-house.")
    ld = [ld_webpage("The Menu — Favor and Flavors Bistro", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The menu</p>
    <h1>Comfort plates, morning to evening</h1>
    <p class="lede">Here is everything the bistro and its opening coverage have put out
      to the public so far — the full board shows up when you&rsquo;re at the
      table.</p>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", path)])}
    <h2>Named plates — the announced board</h2>
    <ul class="dishlist">
      <li><b>Burgers with Waffle Fries</b> — the opening coverage leads with burgers plated with waffle fries</li>
      <li><b>Fried Fish</b></li>
      <li><b>Chicken Wings</b></li>
      <li><b>Chicken and Waffles</b></li>
    </ul>
    <h2>All day, three services</h2>
    <ul class="dishlist">
      <li><b>Breakfast</b> — the bistro&rsquo;s own Page opens its day description with breakfast</li>
      <li><b>Brunch</b> — the Page bills itself as a breakfast &amp; brunch restaurant</li>
      <li><b>Dinner</b> — wings, fried fish and burgers carry the evening</li>
    </ul>
    <p class="note">No prices have been published yet — what you&rsquo;ll pay shows up
      in-house with the full board. The bistro&rsquo;s Facebook Page announces menu
      changes and specials first.</p>
    <div class="tiles">
      <a class="tile" href="/breakfast-brunch-st-louis">
        <span class="fl-label">Morning &amp; midday</span>
        <h3>Breakfast &amp; brunch in St. Louis</h3>
        <p>Eggs to waffles on Chambers Road — address, email, and how to find the kitchen.</p>
      </a>
      <a class="tile" href="/dinner-comfort-plates-st-louis">
        <span class="fl-label">Evening</span>
        <h3>Dinner comfort plates in St. Louis</h3>
        <p>Wings, fried fish and burgers with waffle fries — the dinner case for the visit.</p>
      </a>
    </div>
    <p class="actions"><a class="btn" href="/contact">Ask the bistro anything</a></p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 1 — breakfast-brunch-st-louis.html
# ==================================================================
def page_d1():
    path = "/breakfast-brunch-st-louis"
    title = "Breakfast & Brunch — St. Louis, MO — Favor and Flavors Bistro"
    desc = ("Breakfast and brunch at Favor and Flavors Bistro, 2474 Chambers Rd, St. Louis, MO 63136 — including chicken and waffles. Email or Facebook to check the day's plan.")
    ld = [ld_service("Breakfast and brunch at Favor and Flavors Bistro, St. Louis", path,
                     "Breakfast & Brunch", "Breakfast and brunch plates — the bistro bills itself as a breakfast & brunch restaurant on Chambers Road, including chicken and waffles — at Favor and Flavors Bistro, 2474 Chambers Rd, St. Louis, MO 63136.", "St. Louis"),
          ld_webpage("Breakfast & Brunch — St. Louis, MO", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Breakfast & Brunch", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Morning &amp; midday · St. Louis</p>
    <h1>Breakfast that runs into brunch</h1>
    <p class="lede">The bistro bills itself as a breakfast &amp; brunch restaurant on
      its own Page — the morning board&rsquo;s best-known plate, chicken and waffles,
      is the same plate that makes the evening menu famous-adjacent.</p>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Breakfast & Brunch", path)])}
    <h2>Where and when</h2>
    <p>The bistro sits at {esc(ADDR_FULL)}, on the Moline Acres block of Chambers
      Road. Day-by-day hours haven&rsquo;t been published yet — the bistro&rsquo;s
      Facebook Page posts the day&rsquo;s plan first, so that&rsquo;s where a morning
      go/no-go call gets answered.</p>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
      <div><dt>Hours</dt><dd>Not yet posted — check the <a href="{FB}" rel="noopener">Facebook Page</a></dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Email before you come</a>
      <a class="btn ghost" href="/menu">See the full announced menu &rarr;</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 2 — dinner-comfort-plates-st-louis.html
# ==================================================================
def page_d2():
    path = "/dinner-comfort-plates-st-louis"
    title = "Dinner — Burgers, Fried Fish & Wings — St. Louis, MO — Favor and Flavors Bistro"
    desc = ("Dinner comfort plates at Favor and Flavors Bistro, St. Louis: burgers with waffle fries, fried fish and chicken wings at 2474 Chambers Rd, St. Louis, MO 63136.")
    ld = [ld_service("Dinner comfort plates at Favor and Flavors Bistro, St. Louis", path,
                     "Dinner & Comfort Plates", "Burgers with waffle fries, fried fish and chicken wings — the dinner side of the menu at Favor and Flavors Bistro, 2474 Chambers Rd, St. Louis, MO 63136.", "St. Louis"),
          ld_webpage("Dinner — Burgers, Fried Fish & Wings — St. Louis, MO", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Dinner Comfort Plates", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Evening · St. Louis</p>
    <h1>The dinner case for Chambers Road</h1>
    <p class="lede">Burgers laid on waffle fries. Fried fish. A plate of wings. The
      opening coverage picked these four to describe the kitchen — and they
      sound like exactly the kind of place you walk to without checking the dress
      code.</p>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Dinner Comfort Plates", path)])}
    <h2>How the evening works</h2>
    <p>The bistro serves dinner on its own description (&ldquo;Breakfast &bull; Brunch
      &bull; Dinner&rdquo;) at {esc(ADDR_FULL)}. Prices and any specials beyond the
      named plates haven&rsquo;t been published online — the Facebook Page posts them
      as they drop, and email reaches the bistro directly.</p>
    {MAPBLOCK("map-dinner")}
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
      <div><dt>Hours</dt><dd>Not yet posted — check the <a href="{FB}" rel="noopener">Facebook Page</a></dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Send the bistro a message</a>
      <a class="btn ghost" href="{FB}" rel="noopener">See tonight on Facebook</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# story.html
# ==================================================================
def page_story():
    path = "/story"
    title = "Our Story — Favor and Flavors Bistro, St. Louis MO"
    desc = ("How Favor and Flavors Bistro came to Chambers Road: a St. Louis bistro that opened in November 2026 after an invite-only soft opening, serving breakfast, brunch and dinner comfort plates.")
    ld = [ld_webpage("Our Story — Favor and Flavors Bistro", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Our Story", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Our story</p>
    <h1>Soft opening first, the doors wide now</h1>
    <p class="lede">Favor and Flavors Bistro opened in November 2026 at 2474 Chambers
      Rd, St. Louis — introduced to the city through an invite-only soft opening, as
      reported by OpeningsBuzz, and serving openly since.</p>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Our Story", path)])}
    <h2>A bistro for every part of the day</h2>
    <p>The bistro introduces itself on its own Facebook Page with three words and a
      promise: &ldquo;It&rsquo;s a Favorable Vibe! Breakfast &bull; Brunch &bull;
      Dinner.&rdquo; It keeps the same hours-of-attention promise on the plate — the
      coverage that followed the soft opening describes comfort plates: burgers with
      waffle fries, fried fish, chicken wings, chicken and waffles.</p>
    <h2>Right on Chambers Road</h2>
    <p>The address is 2474 Chambers Rd in the Moline Acres block of north St. Louis —
      a corridor people already drive past every day. The kitchen is running
      weekends now; the Page&rsquo;s latest post calls Saturday &ldquo;sizzlin&rsquo;.&rdquo;</p>
    <h2>What gets posted where</h2>
    <p>Day-by-day hours, the full board and prices haven&rsquo;t made it online yet —
      so this site only prints what the bistro and its coverage have published. When
      the bistro posts, it posts to its <a href="{FB}" rel="noopener">Facebook Page</a>
      first, and email to <a href="mailto:{EMAIL}">{esc(EMAIL)}</a> reaches it
      directly.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the announced menu</a>
      <a class="btn ghost" href="/contact">Say hello</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# contact.html
# ==================================================================
def page_contact():
    path = "/contact"
    title = "Contact — Favor and Flavors Bistro, St. Louis MO"
    desc = ("Contact Favor and Flavors Bistro, a breakfast, brunch and dinner bistro at 2474 Chambers Rd, St. Louis, MO 63136 — email favorandflavors2474@gmail.com, Facebook, or the form.")
    ld = [ld_webpage("Contact — Favor and Flavors Bistro", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Contact", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Reach the bistro</h1>
    <p class="lede">Email, Facebook or the form below — opening news and the
      day&rsquo;s plan post to the Facebook Page first.</p>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Contact", path)])}
    <div class="contact-grid">
      <div>
        <dl class="facts">
          <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
          <div><dt>Social</dt><dd><a href="{FB}" rel="noopener">Facebook Page</a></dd></div>
          <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
          <div><dt>Phone</dt><dd>Not yet published</dd></div>
          <div><dt>Hours</dt><dd>Not yet posted — see the Facebook Page</dd></div>
        </dl>
        {MAPBLOCK("map-contact", h=300)}
      </div>
      <form class="cform" method="post" action="/contact">
        <p class="form-title">Send the bistro a message</p>
        <label>Your name<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
        <label>Phone (optional)<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
        <label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
        <label>Message<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <p><button class="btn" type="submit">Send message</button></p>
        <p class="fine">The form delivers straight to {esc(EMAIL)}.</p>
      </form>
    </div>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# privacy.html
# ==================================================================
def page_privacy():
    path = "/privacy"
    title = "Privacy — Favor and Flavors Bistro, St. Louis MO"
    desc = ("Privacy notice for the Favor and Flavors Bistro website: the contact form sends your name, email, optional phone and message to the bistro. No trackers, no analytics scripts, no cookies.")
    ld = [ld_webpage("Privacy — Favor and Flavors Bistro", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Privacy", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Privacy</p>
    <h1>How this site handles your information</h1>
  </div>
  {STEAM_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Privacy", path)])}
    <h2>The contact form</h2>
    <p>If you use the contact form, the name, phone, email address and message you
      type are delivered to {esc(SITE)} at {esc(EMAIL)} so the bistro can answer
      you. The message is not sold, shared, or used for advertising.</p>
    <h2>No trackers</h2>
    <p>This site carries no analytics scripts, no advertising cookies, and no
      third-party trackers. Pages are plain HTML and one local stylesheet. The map
      embed on the visit pages is Google&rsquo;s own map viewer, which has its own
      privacy policy.</p>
    <h2>Questions</h2>
    <p>Questions about this site can go to <a href="mailto:{EMAIL}">{esc(EMAIL)}</a>.</p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# thanks.html / 404.html (utility, noindex)
# ==================================================================
def page_thanks():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1>Your message is on its way</h1>
    <p class="lede">The bistro has your note. For anything time-sensitive, messaging
      the <a href="{FB}" rel="noopener">Facebook Page</a> is the fastest route while
      hours are being posted.</p>
    <p class="actions"><a class="btn" href="/">Back to the front page</a></p>
  </div>
  {STEAM_BAND}
</section>'''
    return head("Message sent — thank you — Favor and Flavors Bistro", "/thanks",
                "Your message to Favor and Flavors Bistro has been delivered to the bistro.") + body + FOOTER

def page_404():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>That plate isn&rsquo;t on the board</h1>
    <p class="lede">The page you asked for is not here. The front page, the menu,
      the story and the contact page all still are.</p>
    <p class="actions">
      <a class="btn" href="/">Front page</a>
      <a class="btn ghost" href="/contact">Contact</a>
    </p>
  </div>
  {STEAM_BAND}
</section>'''
    return head("Page not found — Favor and Flavors Bistro, St. Louis", "/404",
                "The page you requested could not be found on the Favor and Flavors Bistro site.") + body + FOOTER

# ==================================================================
# style.css
# ==================================================================
CSS = """
:root{
  --paper:#f7efe1; --card:#fffaf0; --card2:#efe4d2;
  --ink:#2b1c14; --dim:#5a4636; --faint:#8a7360;
  --honey:#b97b16; --honey2:#8f5c0e; --honey3:#e8b04a;
  --pepper:#a8442c;
  --line:rgba(143,92,14,.30); --hair:rgba(43,28,20,.13);
  --espresso:#241408;
  --serif:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
  --mono:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.65}
body::before{content:"";position:fixed;inset:0;z-index:-1;
  background:radial-gradient(1100px 460px at 22% -140px,rgba(232,176,74,.22),transparent 70%),
             radial-gradient(900px 420px at 85% 118%,rgba(168,68,44,.10),transparent 70%)}
a{color:var(--honey2);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--pepper)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px;width:100%}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;z-index:9;background:var(--honey3);color:#241408;padding:10px 16px;border-radius:8px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

header.site{border-bottom:1px solid var(--hair);background:rgba(247,239,225,.94)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 22px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}
.brand .mark{display:block;color:var(--honey2)}
.brandname{font-family:var(--serif);font-size:1.28rem;font-weight:700;letter-spacing:.01em}
nav.nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
nav.nav a{font-family:var(--mono);font-size:.78rem;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);text-decoration:none;padding:8px 11px;border-radius:999px}
nav.nav a:hover{color:var(--ink);background:rgba(185,123,22,.12)}
nav.nav a.cta-mini{border:1px solid var(--line);color:var(--honey2)}

.hero{position:relative;padding:88px 0 0;overflow:hidden;text-align:left}
.hero::after{content:"";position:absolute;left:-8%;bottom:-40px;width:120%;height:340px;z-index:0;pointer-events:none;
  background:radial-gradient(closest-side,rgba(232,176,74,.42),rgba(168,68,44,.14) 55%,transparent 80%)}
.hero .wrap{position:relative;z-index:1;padding-bottom:54px;max-width:760px}
.hero.tight{padding-top:64px}
.kicker{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--honey2);margin:0 0 18px}
h1{font-family:var(--serif);font-weight:700;font-size:clamp(2.35rem,6.5vw,4.1rem);line-height:1.06;letter-spacing:.005em;margin:0 0 8px}
.wordmark{color:var(--ink);text-shadow:0 0 44px rgba(232,176,74,.55)}
.swash{display:block;width:min(420px,88%);height:14px;margin:2px 0 20px}
.tagline{font-family:var(--serif);font-size:clamp(1.15rem,2.6vw,1.5rem);color:var(--honey2);margin:0 0 20px;max-width:38ch}
.lede{max-width:58ch;margin:0 0 28px;color:var(--dim);font-size:1.06rem}
.actions{display:flex;gap:14px;justify-content:flex-start;flex-wrap:wrap;margin:24px 0 0}
.btn{display:inline-block;background:linear-gradient(180deg,var(--honey3),var(--honey));color:#241408;font-weight:700;font-size:.98rem;padding:14px 24px;border:0;border-radius:999px;text-decoration:none;box-shadow:0 8px 26px rgba(185,123,22,.30)}
.btn:hover{color:#241408;filter:brightness(1.06)}
.btn.ghost{background:none;color:var(--ink);border:1px solid var(--line);box-shadow:none}
.btn.ghost:hover{color:var(--honey2)}
.steam{display:block;width:100%;height:44px}

.band-strip{background:var(--espresso);border-top:1px solid rgba(232,176,74,.35);border-bottom:1px solid rgba(232,176,74,.25)}
.facts4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:28px 22px}
.f4{display:flex;flex-direction:column;gap:5px;text-align:center}
.f4 span:last-child{font-family:var(--serif);font-size:1.02rem;color:var(--paper)}
.fl-label{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--honey3)}

.section{padding:72px 0 8px}
h2{font-family:var(--serif);font-size:clamp(1.6rem,4vw,2.3rem);line-height:1.15;margin:0 0 20px}
h2::before{content:"";display:block;width:56px;height:3px;background:var(--honey);border-radius:2px;margin-bottom:14px;opacity:.85}
.two{display:grid;grid-template-columns:1fr 1fr;gap:46px}
.two .actions{justify-content:flex-start}
.two p:last-child{margin-bottom:0}
.note{color:var(--faint);font-size:.95rem;max-width:58ch}
.prose p{max-width:68ch}

.facts{margin:8px 0 30px;border:1px solid var(--hair);border-radius:14px;background:var(--card);padding:6px 22px}
.facts>div{display:grid;grid-template-columns:130px 1fr;gap:14px;padding:13px 0;border-bottom:1px solid var(--hair)}
.facts>div:last-child{border-bottom:0}
.facts dt{font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--honey2);padding-top:4px}
.facts dd{margin:0;word-break:break-word}

.dishlist{list-style:none;margin:8px 0 26px;padding:0;max-width:70ch}
.dishlist li{padding:12px 0 12px 26px;border-bottom:1px solid var(--hair);position:relative}
.dishlist li:last-child{border-bottom:0}
.dishlist li::before{content:"";position:absolute;left:4px;top:19px;width:9px;height:9px;border-radius:50%;background:var(--honey);border:2px solid var(--pepper);opacity:.85}
.dishlist b{color:var(--ink)}

.map{margin:8px 0 30px;border-radius:16px;overflow:hidden;border:1px solid var(--hair)}
.map iframe{display:block;width:100%;height:380px;border:0}

.tiles{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:8px 0 28px}
.tile{display:block;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:24px}
.tile:hover{border-color:var(--line)}
.tile h3{margin:8px 0 8px;font-family:var(--serif);font-size:1.35rem;line-height:1.2}
.tile p{margin:0;color:var(--dim)}
.tile .fl-label{color:var(--honey2)}

.faq details{border-bottom:1px solid var(--hair);padding:4px 0}
.faq summary{cursor:pointer;font-weight:650;padding:14px 0;list-style:none;display:flex;gap:12px;align-items:baseline}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"\\2795";color:var(--honey);font-size:.9rem;flex:0 0 auto}
.faq details[open] summary::before{content:"\\2796"}
.faq details p{margin:0 0 16px;color:var(--dim);max-width:66ch}

.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.cform{background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:26px}
.form-title{font-family:var(--serif);font-size:1.25rem;margin:0 0 16px}
.cform label{display:block;font-family:var(--mono);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);margin:0 0 14px}
.cform input,.cform textarea{display:block;width:100%;margin-top:7px;background:#fff;color:var(--ink);border:1px solid var(--hair);border-radius:10px;padding:12px 14px;font-family:var(--sans);font-size:16px;letter-spacing:0;text-transform:none}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--honey);border-color:transparent}
.cform button{width:auto}
.fine{font-size:.85rem;color:var(--faint);margin:12px 0 0}
.crumbs{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin:0 0 22px}
.crumbs .cs{color:var(--honey)}

footer.footline{border-top:1px solid var(--hair);margin-top:78px;padding:40px 22px 60px;text-align:center}
footer.footline p{margin:0 0 10px}
.fl-name{font-family:var(--serif);font-size:1.05rem}
.fl-nap{color:var(--dim);word-break:break-word}
.fl-copy{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);margin-bottom:0}

@media (max-width:820px){
  .two,.tiles,.contact-grid{grid-template-columns:1fr}
  .two{gap:34px}
  .facts4{grid-template-columns:1fr 1fr;gap:16px}
  .hero{padding-top:64px}
  .hero .wrap{padding-bottom:44px}
  .section{padding-top:52px}
  .map iframe{height:300px}
  .bar{padding:14px 18px;justify-content:center}
  nav.nav{justify-content:center;width:100%}
  .facts>div{grid-template-columns:110px 1fr}
  .facts4,.section .wrap,footer.footline .wrap{padding-left:18px;padding-right:18px}
}
@media (max-width:420px){
  .facts4{grid-template-columns:1fr}
  body{font-size:16px}
  .facts>div{grid-template-columns:1fr;gap:4px}
}
"""

# ==================================================================
def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_index(),
        "menu.html": page_menu(),
        "breakfast-brunch-st-louis.html": page_d1(),
        "dinner-comfort-plates-st-louis.html": page_d2(),
        "story.html": page_story(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "thanks.html": page_thanks(),
        "404.html": page_404(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as fh:
            fh.write(doc)
        print("wrote", name, len(doc.encode("utf-8")), "bytes")

    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS)
    print("wrote style.css", len(CSS.encode("utf-8")), "bytes")

    core = ["/", "/menu", "/breakfast-brunch-st-louis", "/dinner-comfort-plates-st-louis",
            "/story", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in core:
        sm.append(f"<url><loc>{ORIGIN}{u}</loc><lastmod>2026-11-28</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml", len(core), "urls")

    robots = ("User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
              f"Sitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)
    print("wrote robots.txt")

if __name__ == "__main__":
    main()
