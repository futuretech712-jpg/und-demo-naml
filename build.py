#!/usr/bin/env python3
"""Build the NAML 2027 demo site and the WordPress/Elementor HTML blocks.

  python3 build.py

src/pages/*.html  -> ./<page>.html          (demo site with header, menu and footer)
                  -> wordpress/<page>.html  (one self-contained block per page for an
                                             Elementor HTML widget: fonts + CSS + content + JS)
Placeholders in pages: {{base}} asset path, {{link:page}} internal link, {{svg:name}} illustration.
"""
import pathlib, re, hashlib

ROOT = pathlib.Path(__file__).parent
SITE_URL = "https://futuretech712-jpg.github.io/und-demo-naml/"  # used for images in WordPress blocks
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;600&display=swap">'

# Registration form. Fill ONE of these when Paperform is ready, then run build.py:
PAPERFORM_ID = "bh3vtglh"   # e.g. "naml2027" (from paperform.co/... embed code)
MAILING_URL = "https://forms.osi.apps.mil/Pages/ResponsePage.aspx?id=AD4z43fIh0u2rUXpQt4XUKeZlzDe_aZAmYZM6NujqfJUMEwzM0FCNlY3UEw3RFg2MURSMzBQUVMyRS4u"
HOTEL_IMG = ""  # hotel photo URL (WordPress Media Library); empty shows the radar card
HOTEL_URL = "https://www.hyatt.com/events/en-US/group-booking/JOLLA/35469831/G-NAM7"  # discounted room reservation link; empty shows "coming soon"
PAPERFORM_URL = "https://naml2027registration.paperform.co/"  # e.g. "https://naml2027.paperform.co" (used for the button / fallback link)

def register_embed():
    if PAPERFORM_ID:
        return (f'<div class="regform"><div data-paperform-id="{PAPERFORM_ID}"></div></div>'
                '<script>(function(){var s=document.createElement("script");s.src="https://paperform.co/__embed.min.js";document.body.appendChild(s);})()</script>'
                + (f'<p class="note">Form not loading? <a href="{PAPERFORM_URL}" target="_blank" rel="noopener">Open the registration form</a>.</p>' if PAPERFORM_URL else ''))
    if PAPERFORM_URL:
        return (f'<div class="regform soon"><h3>Registration is open</h3><p>Complete the NAML 2027 registration form.</p>'
                f'<a class="btn pri" href="{PAPERFORM_URL}" target="_blank" rel="noopener">Open the registration form</a></div>')
    return ('<div class="regform soon"><h3>Registration opens soon</h3>'
            '<p>The registration form will appear here. Check back soon, or email '
            '<a href="mailto:naml2027@underline.io?subject=NAML%202027%20registration">naml2027@underline.io</a> to be notified.</p></div>')

WP_HEADER_REF = 278  # synced pattern "NAML header" on naml2027.org
WP_FOOTER_REF = 279  # synced pattern "NAML footer"

PAST = [  # Previous workshops: straight to the Underline library (no page of their own)
    ("2026", "https://underline.io/events/508/library/907"),
    ("2025", "https://underline.io/events/477/library/863"),
    ("2024", "https://underline.io/events/450/library/864"),
    ("2023", "https://underline.io/events/402/library/895"),
    ("2022", "https://underline.io/events/274/library/892"),
    ("2021", "https://underline.io/events/81/library/887"),
]
PAST_ALL = "https://underline.io/publisher/afcea"

CFP_URL = "https://sites.google.com/go.spawar.navy.mil/naml/naml-2027"
# Announcement bar inside the sticky header, home page only. Set to "" to remove.
NOTICE = ""  # abstract deadline (13. 12. 2026) passed; removed 14. 12.
# Early Bird banner under the header on every page (live 15. 12. 2026). JS hides it after EARLY_BIRD_END. Set to "" to remove.
EARLY_BIRD_END = "2027-02-19T23:59:59-12:00"
EARLY_BIRD = f'''
  <div class="ebbar" data-eb="{EARLY_BIRD_END}"><div class="in">
    <p class="tx"><span class="tag">Early Bird</span><span><strong>Rates end February 19</strong> or after the first 200 registrants. Register now and save.</span></p>
    <div class="clock"><small>Early Bird<br>ends in</small><div class="t" aria-label="Time left until Early Bird rates end"><b data-u="d">00</b><i>d</i><b data-u="h">00</b><i>h</i><b data-u="m">00</b><i>m</i><b data-u="s">00</b><i>s</i></div></div>
  </div></div>'''

MENU = [  # (page, label)
    ("index", "Home"),
    ("registration", "Register"),
    ("agenda", "Agenda"),
    ("venues", "Venue"),
    ("attendance-info", "Attendance Info"),
    ("organizers", "Organizers"),
    ("sponsors", "Sponsors"),
]

def site_link(p): return "index.html" if p == "index" else f"{p}.html"
WP_SLUG = {"venues": "venue"}  # WordPress slug differs from page file name
def wp_link(p): return "/" if p == "index" else f"/{WP_SLUG.get(p, p)}/"

def render(body, link, base):
    body = body.replace("{{part:register}}", (ROOT / "src/parts/register.html").read_text().strip())
    body = body.replace("{{register_embed}}", register_embed())
    body = re.sub(r"\{\{part:([\w-]+)\}\}", lambda m: (ROOT / "src/parts" / f"{m[1]}.html").read_text().strip(), body)
    body = re.sub(r"\{\{svg:([\w-]+)\}\}", lambda m: (ROOT / "src/svg" / f"{m[1]}.svg").read_text().strip(), body)
    body = re.sub(r"\{\{link:([\w-]+)\}\}", lambda m: link(m[1]), body)
    vis = ('<div class="hvis map"><iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3351.0415939258082!2d-117.22549229999998!3d32.870618900000004!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x80dc06d4121922ed%3A0xa9d27cf2a30e1fb6!2sHyatt%20Regency%20La%20Jolla%20at%20Aventine!5e0!3m2!1sen!2shr!4v1796648839261!5m2!1sen!2shr" title="Map: Hyatt Regency La Jolla at Aventine" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>')
    body = body.replace("{{hotel_visual}}", vis)
    if HOTEL_URL:
        body = body.replace("{{hotel_text}}", "Book through the link below to get the NAML 2027 group rate.").replace("{{hotel_btn}}", f'<a class="btn pri" href="{HOTEL_URL}" target="_blank" rel="noopener">Book your room at the group rate</a>')
    else:
        body = body.replace("{{hotel_text}}", "The group rate booking link will be posted here as soon as the hotel confirms it.").replace("{{hotel_btn}}", '<span class="btn dis" aria-disabled="true">Discounted room link coming soon</span>')
    body = body.replace("{{hotel_url}}", HOTEL_URL).replace("{{cfp}}", CFP_URL)
    return body.replace("{{mailing}}", MAILING_URL).replace("{{base}}", base)

SHOW_PAST_IN_MENU = False  # Previous Workshops u headeru skriven (7. 12. 2026), ostaje u footeru

def header(active, link=None, base=""):
    """Site header. Desktop nav + a JS-free mobile menu (<details>), so it also works on WordPress plans that strip scripts."""
    link = link or site_link
    def items(cls):
        out = []
        for p, label in MENU:
            if p == "registration":
                continue
            out.append(f'          <a href="{link(p)}"{" aria-current=\"page\"" if p == active else ""}>{label}</a>')
            if p == "sponsors" and SHOW_PAST_IN_MENU:
                if cls == "d":
                    out.append('          <div class="dd"><span class="ddt" tabindex="0" role="button" aria-haspopup="true">Previous Workshops</span><div class="ddl">'
                               + "".join(f'<a href="{u}" target="_blank" rel="noopener">NAML {y}</a>' for y, u in PAST)
                               + f'<a href="{PAST_ALL}" target="_blank" rel="noopener">All AFCEA events</a></div></div>')
                else:
                    out.append('          <span class="mgrp">Previous Workshops</span>')
                    out += [f'          <a class="msub" href="{u}" target="_blank" rel="noopener">NAML {y}</a>' for y, u in PAST]
        if cls == "d":
            out.append(f'          <a class="btn pri reg" href="{link("registration")}"{" aria-current=\"page\"" if active == "registration" else ""}>Register</a>')
        return "\n".join(out)
    return f'''<header class="top">
    <div class="wrap">
      <a class="brand" href="{link("index")}" aria-label="NAML 2027 home"><img src="{base}assets/img/naml27-logo-color.webp" alt="NAML, Naval Applications of Machine Learning" width="1210" height="656"></a>
      <nav class="menu" aria-label="Main">
{items("d")}
      </nav>
      <a class="btn pri mreg" href="{link("registration")}">Register</a>
      <details class="mnav">
        <summary aria-label="Open menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="mlbl"></span></summary>
        <nav aria-label="Main (mobile)">
{items("m")}
        </nav>
      </details>
    </div>{NOTICE}
  </header>{EARLY_BIRD}'''

FOOTER = '''<footer class="band foot" id="contact">
    <div class="wrap fjoin">
      <div><h3>Stay in the loop</h3><p>Updates on registration, the program and deadlines.</p></div>
      <a class="btn pri" href="''' + MAILING_URL + '''" target="_blank" rel="noopener">Join our mailing list</a>
    </div>
    <div class="wrap">
      <div>
        <img src="assets/img/naml27-logo-white.webp" alt="NAML, Naval Applications of Machine Learning" width="1210" height="656">
        <p style="margin:0">The 11th Annual Workshop on Naval Applications of Machine Learning<br>April 12-15, 2027, San Diego, California</p>
      </div>
      <div>
        <h3>Workshop</h3>
        <ul>''' + "".join(f'<li><a href="{site_link(p)}">{l}</a></li>' for p, l in MENU[1:]) + '''<li><a href="index.html#faq">FAQ</a></li></ul>
      </div>
      <div>
        <h3>Previous Workshops</h3>
        <ul class="yrs">''' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">NAML {y}</a></li>' for y, u in PAST) + '''<li><a href="''' + PAST_ALL + '''" target="_blank" rel="noopener">All AFCEA events</a></li></ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><small>Registration support</small><a href="mailto:naml2027@underline.io?subject=NAML%202027%20registration">naml2027@underline.io</a></li>
          <li><small>Other questions</small><a href="mailto:naml@us.navy.mil?subject=NAML%202027%20question">naml@us.navy.mil</a></li>
          <li><small>Sponsorship (AFCEA San Diego)</small><a href="mailto:michael.lindsey@hpe.com?subject=NAML%202027%20sponsorship">michael.lindsey@hpe.com</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap fine"><span>Contact the organizers at <a href="mailto:naml@us.navy.mil?subject=NAML%202027%20question">naml@us.navy.mil</a> with any additional questions.</span><span>NAML 2027. Organized by AFCEA San Diego and NIWC Pacific, with Underline Science.</span></div>
    <div class="wrap fine copy"><span>&copy; 2026 All Rights Reserved. Designed and developed by <a href="https://underline.io/events" target="_blank" rel="noopener">Underline Science</a></span></div>
  </footer>'''

WP_FIX = """body:has(.naml-page){overflow-x:clip;margin:0}
.naml.naml-page{width:100vw!important;max-width:100vw!important;margin:0 calc(50% - 50vw)!important;padding:0!important;position:relative;left:0}
.wp-site-blocks:has(.naml-page),.wp-block-post-content:has(.naml-page),main:has(> .naml-page),main:has(.naml-page){padding:0!important;margin:0!important;max-width:none!important;gap:0!important}
.wp-block-post-content:has(.naml-page) > *{margin-block-start:0!important;margin-block-end:0!important}
body:has(.naml-page) .wp-site-blocks > header,body:has(.naml-page) .wp-site-blocks > footer,body:has(.naml-page) header.wp-block-template-part,body:has(.naml-page) footer.wp-block-template-part,body:has(.naml-page) .wp-block-post-title{display:none!important}
body:has(.naml-page) .wp-site-blocks{padding-top:0!important;padding-bottom:0!important}
body:has(.naml-page) .sharedaddy,body:has(.naml-page) .sd-sharing-enabled,body:has(.naml-page) .jetpack-likes-widget-wrapper,body:has(.naml-page) #jp-post-flair{display:none!important}
body.admin-bar .naml-page .top{top:32px}
@media (max-width:782px){body.admin-bar .naml-page .top{top:46px}}
@media (max-width:600px){body.admin-bar .naml-page .top{top:0}}"""

def wp_footer():
    f = FOOTER.replace('href="index.html#faq"', 'href="/#faq"').replace('src="assets/', 'src="' + SITE_URL + 'assets/')
    return re.sub(r'href="([\w-]+)\.html"', lambda m: f'href="{wp_link(m[1])}"', f)

WP_UP = "https://naml2027.org/wp-content/uploads/2026/12/"
WP_MEDIA = {  # images copied into the naml2027.org Media Library (7. 12. 2026)
    SITE_URL + "assets/img/naml27-logo-color.webp": WP_UP + "naml27-logo-color-1210.png",
    SITE_URL + "assets/img/naml27-logo-white.webp": WP_UP + "naml27-logo-white-1210.png",
    SITE_URL + "assets/img/underline-logo.png": WP_UP + "underline-logo.png",
    SITE_URL + "assets/img/rafael-grabovica.jpg": WP_UP + "rafael-grabovica.jpg",
    SITE_URL + "assets/img/niwc-access-map.webp": WP_UP + "niwc-access-map.webp",
    "https://naml2026.org/wp-content/uploads/elementor/thumbs/afcea_logosquare-rf6e5ypwds1givn7r6bfo9qdbnn12xabfway7m3zrk.png": WP_UP + "afcea-san-diego-logo.png",
    "https://naml2026.org/wp-content/uploads/elementor/thumbs/NIWC-Pacific-Logo-Black-Text-for-Light-Bkgnd-square-rf6e6m7v4mxml4p2xyh3wlsw6af7fcvlv4m37j55g0.png": WP_UP + "niwc-pacific-logo.png",
    "https://naml2026.org/wp-content/uploads/2026/05/ignitedigital-logo-full-color-rgb-4.png": WP_UP + "ignitedigital-logo-full-color-rgb-4.png",
    "https://naml2026.org/wp-content/uploads/2026/05/cavu-jpeg.jpg": WP_UP + "cavu-jpeg.jpg",
    "https://naml2026.org/wp-content/uploads/2026/05/XSITE-logo-blue-1-1.png": WP_UP + "XSITE-logo-blue-1-1.png",
    "https://naml2026.org/wp-content/uploads/2026/05/Noblis_CMYK-1.png": WP_UP + "Noblis_CMYK-1.png",
    "https://naml2026.org/wp-content/uploads/2026/05/DEL_PRI_RGB.png": WP_UP + "DEL_PRI_RGB.png",
    "https://naml2026.org/wp-content/uploads/2026/05/BAH_Wordmark_Stacked_Black-1.png": WP_UP + "BAH_Wordmark_Stacked_Black-1.png",
    "https://naml2026.org/wp-content/uploads/2025/12/Olivera-Peroli-Zodan-e1764588582163-400x400.png": WP_UP + "olivera-peroli-zodan.png",
    "https://naml2026.org/wp-content/uploads/2025/11/racurato@deloitte.com-f432c3e8-e1763988758152-400x400.jpg": WP_UP + "rachelle-curato.jpg",
    "https://naml2026.org/wp-content/uploads/2025/11/Pedro3-e1764593141520-400x400.png": WP_UP + "pedro-forero.png",
    "https://naml2026.org/wp-content/uploads/2025/11/EHausmann_headshot2-e1763987136752-400x400.jpg": WP_UP + "erin-hausmann.jpg",
}

def wp_assets(html):
    """WordPress output: images from the site's Media Library, calendar file inline, no external fallbacks."""
    for a, b in WP_MEDIA.items():
        html = html.replace(a, b)
    html = re.sub(r'onerror="if\(!this\.dataset\.f\)\{[^"]*\}"', 'onerror="this.remove()"', html)
    ics = ROOT / "assets/cal/naml2027-workshop.ics"
    if ics.exists():
        from urllib.parse import quote
        html = html.replace('href="' + SITE_URL + 'assets/cal/naml2027-workshop.ics"', 'href="data:text/calendar;charset=utf-8,' + quote(ics.read_text()) + '"')
    html = re.sub(r"<!--(?! /?wp:).*?-->\n?", "", html, flags=re.S)
    left = re.findall(r'(?:src|href)="(https://(?:futuretech712-jpg\.github\.io|naml2026\.org)[^"]*)"', html)
    if left:
        print("WARNING external assets left:", left)
    return html

VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}

def split_top(html):
    """Split HTML into top-level elements; tiny ones (stripes, spacers) join the next element."""
    parts, depth, start, i = [], 0, None, 0
    for m in re.finditer(r"<!--.*?-->|<(/?)([a-zA-Z][\w-]*)[^>]*?(/?)>", html, re.S):
        if m.group(0).startswith("<!--"):
            continue
        close, tag, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if tag in ("script", "style") and not close:
            pass
        if not close:
            if depth == 0:
                start = m.start()
            if tag not in VOID and not selfc and tag != "svg" or tag == "svg" and not selfc:
                depth += 1
            elif depth == 0:
                parts.append(html[start:m.end()]); start = None
        else:
            depth -= 1
            if depth == 0:
                parts.append(html[start:m.end()]); start = None
    merged, carry = [], ""
    for p in parts:
        if len(p) < 400:
            carry += p + "\n"
        else:
            merged.append(carry + p); carry = ""
    if carry:
        merged.append(carry) if not merged else merged.__setitem__(-1, merged[-1] + "\n" + carry)
    return merged

def main():
    css = (ROOT / "assets/css/naml.css").read_text()
    js = (ROOT / "assets/js/naml.js").read_text()
    ver = hashlib.md5((css + js).encode()).hexdigest()[:8]  # cache-busting
    # WordPress blocks ship without code comments
    css_wp = re.sub(r"/\*.*?\*/\s*", "", css, flags=re.S)
    js_wp = re.sub(r"^\s*//.*\n", "", re.sub(r"/\*.*?\*/\s*", "", js, flags=re.S), flags=re.M)
    (ROOT / "wordpress").mkdir(exist_ok=True)
    for src in sorted((ROOT / "src/pages").glob("*.html")):
        page = src.stem
        raw = src.read_text()
        title = re.search(r"title:\s*(.*?)\s*\|\s*nav:", raw)[1]
        body = re.sub(r"^<!--.*?-->\n", "", raw, count=1)

        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="NAML 2027, the 11th Annual Workshop on Naval Applications of Machine Learning, April 12-15, 2027, San Diego, California.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NAML 2027">
<meta property="og:title" content="{title}">
<meta property="og:description" content="Naval Applications of Machine Learning, April 12-15, 2027, San Diego, California. Registration opens soon.">
<meta property="og:image" content="{SITE_URL}assets/img/og-naml2027.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#02565E">
<link rel="icon" href="assets/img/favicon.ico" sizes="any">
<link rel="icon" href="assets/img/favicon.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="assets/css/naml.css?v={ver}">
<style>body{{margin:0}}html{{scroll-padding-top:90px}}</style>
</head>
<body>
<div class="naml">
  <a class="skip" href="#main">Skip to content</a>
  {header(page)}
  <main id="main" tabindex="-1">
{render(body, site_link, "")}
  </main>
  {FOOTER}
</div>
<script src="assets/js/naml.js?v={ver}"></script>
</body>
</html>
'''
        (ROOT / f"{page}.html").write_text(html)

        wp = f'''{FONTS}
<style>
{WP_FIX}
{css_wp}
</style>
<div class="naml naml-page">
  {header(page, wp_link, SITE_URL)}
  <main id="main">
{render(body, wp_link, SITE_URL)}
  </main>
  {wp_footer()}
</div>
<script>
{js_wp}
</script>
'''
        (ROOT / "wordpress" / f"{page}.html").write_text(wp_assets(wp))
        print("built", page)

    # WordPress header block (paste into the theme's Header template part)
    hdr = f'''<!-- NAML 2027, HEADER block for the WordPress theme Header (Appearance > Editor > Patterns > Template parts > Header).
     Replace the theme's navigation with one Custom HTML block containing this file. No JavaScript needed. -->
{FONTS}
<style>
{css_wp}
</style>
<div class="naml">
  {header("", wp_link, SITE_URL)}
</div>
'''
    (ROOT / "wordpress" / "_header.html").write_text(hdr)
    # Split build for the WordPress connector: one site CSS, a shared header and footer
    # (synced patterns) and each page as small Custom HTML blocks, one per top-level section.
    sp = ROOT / "wordpress" / "blocks"
    (sp / "pages").mkdir(parents=True, exist_ok=True)
    (sp / "site.css").write_text(WP_FIX + "\n" + css_wp.strip() + "\n.wp-block-post-content>.naml-page,.entry-content>.naml-page{margin-block-start:0}\n")
    (sp / "header.html").write_text(wp_assets("<!-- wp:html -->\n" + FONTS + '\n<div class="naml naml-page">\n' + header("", wp_link, SITE_URL) + '\n<main id="main">\n' + render("{{part:boot}}", wp_link, SITE_URL) + '\n<!-- /wp:html -->\n'))
    (sp / "footer.html").write_text(wp_assets("<!-- wp:html -->\n</main>\n" + wp_footer() + "\n</div>\n<script>\n" + js_wp.strip() + "\n</script>\n<!-- /wp:html -->\n"))
    for src in sorted((ROOT / "src/pages").glob("*.html")):
        raw = src.read_text()
        body = render(re.sub(r"^<!--.*?-->\n", "", raw, count=1).replace("{{part:boot}}", ""), wp_link, SITE_URL)
        parts = split_top(body)
        out = f"<!-- wp:block {{\"ref\":{WP_HEADER_REF}}} /-->\n\n"
        for p in parts:
            out += "<!-- wp:html -->\n" + p.strip() + "\n<!-- /wp:html -->\n\n"
        out += f"<!-- wp:block {{\"ref\":{WP_FOOTER_REF}}} /-->\n"
        (sp / "pages" / (src.stem + ".html")).write_text(wp_assets(out))
    print("built wordpress/blocks")

    ftr = f'''<!-- NAML 2027, FOOTER block for the WordPress theme Footer template part. Paste after _header.html CSS is on the page (or keep the <style> below). -->
{FONTS}
<style>
{css_wp}
</style>
<div class="naml">
  {wp_footer()}
</div>
'''
    (ROOT / "wordpress" / "_footer.html").write_text(ftr)
    print("built _header, _footer")

if __name__ == "__main__":
    main()
