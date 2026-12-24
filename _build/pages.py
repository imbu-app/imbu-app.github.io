#!/usr/bin/env python3
"""Writes the website's pages, in English (top folder) and Arabic (ar/).

    python3 _build/pages.py

Change the words in texts.py, not in the generated .html files. GitHub Pages
does not publish folders that start with "_", so this one stays off the site.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts import EMAIL, T  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The site's address, with the / at the end.
SITE = "https://imbu-app.github.io/"
# Fill this in once the app is out; until then the page says "coming soon".
PLAY = ""  # https://play.google.com/store/apps/details?id=app.qatra
SHOT = (520, 985)  # the size of the pictures, see pictures.py

STYLE = """
    :root {
      --blue: #1577bc;
      --deep: #0a4a7c;
      --edge: #d3e5f1;
      --ink: #12303f;
      --soft: #4b6674;
      --water: #5cc8f0;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Noto Sans", "Segoe UI", system-ui, -apple-system, Roboto, sans-serif;
      color: var(--ink);
      background: #eff7fb linear-gradient(#2f9bd8 0, var(--blue) 260px, var(--deep) 560px, #eff7fb 560px) no-repeat;
      min-height: 100vh;
      line-height: 1.65;
    }
    body:lang(ar) { font-family: "Noto Sans Arabic", "Segoe UI", Tahoma, system-ui, sans-serif; line-height: 1.8; }
    main { max-width: 860px; margin: 0 auto; padding: 20px 16px 40px; }
    a { color: var(--deep); }
    a:focus-visible { outline: 3px solid #ffb84d; outline-offset: 3px; }
    nav.langs { display: flex; justify-content: center; gap: 6px; margin: 0 0 18px; }
    nav.langs a {
      padding: 4px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.16);
      color: #fff;
      text-decoration: none;
      font-size: 0.95rem;
    }
    nav.langs a[aria-current] { background: #fff; color: var(--deep); font-weight: bold; }
    header { text-align: center; color: #fff; }
    header img.logo { width: 120px; height: 120px; filter: drop-shadow(0 8px 14px rgba(3, 35, 64, 0.4)); }
    h1 { margin: 8px 0 0; font-size: 2.7rem; line-height: 1.2; }
    .tagline { margin: 6px 0 18px; font-size: 1.2rem; }
    .get { margin: 0 0 26px; }
    .soon {
      display: inline-block;
      padding: 9px 22px;
      border-radius: 999px;
      background: #fff;
      color: var(--deep);
      font-weight: bold;
    }
    .card {
      background: #fff;
      border: 1px solid var(--edge);
      border-radius: 20px;
      box-shadow: 0 8px 24px rgba(10, 60, 100, 0.10);
      padding: 24px;
      margin: 0 0 22px;
    }
    .notice { background: #fff8e8; border: 2px solid #e0a02c; }
    h2 { margin: 0 0 14px; font-size: 1.35rem; }
    p { margin: 0 0 12px; }
    .card p:last-child { margin-bottom: 0; }
    ul.features { list-style: none; padding: 0; margin: 0; }
    ul.features li { position: relative; padding: 0 0 10px; padding-inline-start: 30px; }
    ul.features li::before {
      content: "";
      position: absolute;
      inset-inline-start: 4px;
      top: 0.55em;
      width: 13px;
      height: 13px;
      border-radius: 0 50% 50% 50%;
      transform: rotate(45deg);
      background: linear-gradient(135deg, var(--water), var(--blue));
    }
    .shots { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
    .two { grid-template-columns: repeat(2, 1fr); max-width: 520px; margin: 18px auto 0; }
    .shot { display: block; width: 100%; height: auto; border: 1px solid var(--edge); border-radius: 18px; }
    .links { text-align: center; }
    .button {
      display: inline-block;
      margin: 6px;
      padding: 11px 26px;
      border-radius: 999px;
      border: 2px solid var(--deep);
      background: var(--deep);
      color: #fff;
      font-weight: bold;
      text-decoration: none;
    }
    .button:hover { background: #07395f; }
    .button.light { background: #fff; color: var(--deep); }
    .button.light:hover { background: #e4f2fa; }
    footer { text-align: center; color: var(--soft); font-size: 0.9rem; }
    footer p { margin: 0 0 4px; }
    @media (max-width: 600px) {
      h1 { font-size: 2.2rem; }
      .card { padding: 18px 16px; }
      .shots { gap: 8px; }
      .shot { border-radius: 10px; }
    }
"""

TEXT_STYLE = """
    body {
      font-family: "Noto Sans", "Segoe UI", system-ui, -apple-system, Roboto, Arial, sans-serif;
      max-width: 800px;
      margin: 32px auto;
      padding: 0 20px;
      line-height: 1.7;
      color: #1c3442;
      background: #fff;
    }
    body:lang(ar) { font-family: "Noto Sans Arabic", "Segoe UI", Tahoma, Arial, sans-serif; line-height: 1.85; }
    h1, h2, a { color: #0a4a7c; }
    h1 { line-height: 1.3; }
    h2 { margin-top: 1.8em; font-size: 1.25rem; }
    li { margin-bottom: 6px; }
    .home { display: inline-flex; align-items: center; gap: 10px; font-weight: bold; text-decoration: none; }
    .home img { width: 40px; height: 40px; }
    nav.langs { margin: 12px 0 0; display: flex; gap: 14px; font-size: 0.95rem; }
    nav.langs a[aria-current] { font-weight: bold; text-decoration: none; }
    .date { color: #4b6674; }
    .note { background: #e4f2fa; border-radius: 10px; padding: 12px 16px; }
    .warn { background: #fff8e8; border: 2px solid #e0a02c; }
    footer { margin-top: 40px; border-top: 1px solid #d3e5f1; padding-top: 18px; color: #4b6674; }
"""


def a(s):
    return html.escape(s, quote=True)


def prefix(code):
    """The way from a language's folder to the site's root."""
    return "" if code == "en" else "../"


def page_url(code, page):
    return SITE + ("" if code == "en" else code + "/") + ("" if page == "index.html" else page)


def head(code, page, title, desc, style):
    up, t = prefix(code), T[code]
    out = ['<!DOCTYPE html>',
           '<html lang="%s"%s>' % (code, ' dir="rtl"' if code == "ar" else ""),
           '<head>',
           '  <meta charset="UTF-8">',
           '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
           '  <title>%s</title>' % a(title),
           '  <link rel="canonical" href="%s">' % page_url(code, page)]
    if desc:
        out += ['  <meta name="description" content="%s">' % a(desc),
                '  <meta property="og:title" content="%s">' % a(t["title"]),
                '  <meta property="og:description" content="%s">' % a(desc),
                '  <meta property="og:url" content="%s">' % page_url(code, page),
                '  <meta property="og:image" content="%simages/%scard.jpg">' % (SITE, "" if code == "en" else code + "/")]
    for c in T:
        out.append('  <link rel="alternate" hreflang="%s" href="%s">' % (c, page_url(c, page)))
    out += ['  <link rel="alternate" hreflang="x-default" href="%s">' % page_url("en", page),
            '  <link rel="icon" type="image/png" href="%simages/favicon.png">' % up,
            '  <style>' + style.rstrip(), '  </style>', '</head>', '<body>']
    return out


def langs_nav(code, page):
    out = ['<nav class="langs" aria-label="%s">' % a(T[code]["langlabel"])]
    for c in T:
        href = prefix(code) + ("" if c == "en" else c + "/") + page
        cur = ' aria-current="page"' if c == code else ""
        out.append('  <a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (href, c, c, cur, T[c]["name"]))
    return out + ['</nav>']


def index(code):
    t, up = T[code], prefix(code)

    def shot(name, alt):
        return '    <img class="shot" src="images/%s.webp" alt="%s" width="%d" height="%d" loading="lazy">'.replace(
            "images/", up + "images/" + ("" if code == "en" else code + "/")) % (name, a(alt), *SHOT)

    get = '<a class="button light" href="%s">%s</a>' % (PLAY, t["getit"]) if PLAY else '<span class="soon">%s</span>' % t["soon"]
    out = head(code, "index.html", t["title"], t["desc"], STYLE) + ['<main>'] + langs_nav(code, "index.html")
    out += ['<header>',
            '  <img class="logo" src="%simages/logo.webp" alt="" width="240" height="240">' % up,
            '  <h1>%s</h1>' % t["app"],
            '  <p class="tagline">%s</p>' % t["tagline"],
            '  <p class="get">%s</p>' % get,
            '</header>', '',
            '<section class="card">',
            '  <p>%s</p>' % t["intro"],
            '  <ul class="features">']
    out += ['    <li><strong>%s</strong> %s</li>' % f for f in t["features"]]
    out += ['  </ul>', '</section>', '',
            '<section class="card notice" id="disclaimer">',
            '  <h2>%s</h2>' % t["disctitle"],
            '  <p>%s</p>' % t["disc"],
            '  <p><a href="disclaimer.html"><b>%s</b></a></p>' % t["discmore"],
            '</section>', '',
            '<section class="card">',
            '  <h2>%s</h2>' % t["shots"],
            '  <div class="shots">']
    out += [shot(n, alt) for n, alt in zip(("home", "stats", "dark"), t["alts"])]
    out += ['  </div>', '</section>', '',
            '<section class="card">',
            '  <h2>%s</h2>' % t["plustitle"],
            '  <p>%s</p>' % t["plus"],
            '  <div class="shots two">']
    out += [shot(n, alt) for n, alt in zip(("people", "look"), t["plusalts"])]
    out += ['  </div>', '</section>', '',
            '<section class="card links">',
            '  <h2>%s</h2>' % t["linkstitle"],
            '  <a class="button" href="disclaimer.html">%s</a>' % t["disctitle"],
            '  <a class="button" href="privacy-policy.html">%s</a>' % t["privacy"],
            '  <a class="button light" href="mailto:%s">%s</a>' % (EMAIL, t["contact"]),
            '</section>', '',
            '<footer>',
            '  <p>&copy; 2026 %s</p>' % t["app"],
            '  <p>%s</p>' % t["marks"],
            '</footer>', '</main>', '</body>', '</html>', '']
    return "\n".join(out)


def text_page(key, page):
    def write(code):
        t, up = T[code], prefix(code)
        p = t[key]
        out = head(code, page, p["title"], None, TEXT_STYLE)
        out += ['<a class="home" href="index.html"><img src="%simages/logo.webp" alt="">%s</a>' % (up, t["app"])]
        out += langs_nav(code, page)
        out += ['', '<h1>%s</h1>' % p["h1"], '<p class="date">%s</p>' % p["date"],
                '<p class="note%s">%s</p>' % (" warn" if key == "disclaimer" else "", p["short"]), '']
        for title, *blocks in p["sections"]:
            out.append('<h2>%s</h2>' % title)
            for block in blocks:
                if isinstance(block, list):
                    out += ['<ul>'] + ['  <li>%s</li>' % li for li in block] + ['</ul>']
                elif block == "@contact":
                    out.append('<p><strong>%s</strong> <a href="mailto:%s"><bdi>%s</bdi></a></p>' % (t["email"], EMAIL, EMAIL))
                else:
                    out.append('<p>%s</p>' % block)
            out.append('')
        other, name = ("policy", "privacy") if key == "disclaimer" else ("disclaimer", "disctitle")
        out += ['<footer>&copy; 2026 %s &middot; <a href="%s">%s</a></footer>' % (t["app"], PAGES[other], t[name]), '</body>', '</html>', '']
        return "\n".join(out)
    return write


PAGES = {"disclaimer": "disclaimer.html", "policy": "privacy-policy.html"}


def main():
    pages = {"index.html": index, **{page: text_page(key, page) for key, page in PAGES.items()}}
    for code in T:
        d = ROOT if code == "en" else os.path.join(ROOT, code)
        os.makedirs(d, exist_ok=True)
        for name, write in pages.items():
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(write(code))
            print("wrote", os.path.relpath(os.path.join(d, name), ROOT))


if __name__ == "__main__":
    main()
