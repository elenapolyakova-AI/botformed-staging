#!/usr/bin/env python3
"""Builds the Botformed website into plain HTML files.

  python3 _src/build.py staging   draft copy, hidden from search engines
  python3 _src/build.py live      final files for botformed.com

Words that may still change (story, services) are in content.py.
The form key is in SITE below: one place, used by both forms.
Folders whose names start with "_" are not served by GitHub Pages.
"""
import html, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from content import PAGES, NAV, SITE

ROOT = Path(__file__).resolve().parent.parent
MODE = sys.argv[1] if len(sys.argv) > 1 else 'staging'
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT
BASE = {'staging': 'https://elenapolyakova-ai.github.io/botformed-staging/', 'live': 'https://botformed.com/'}[MODE]
DRAFT = MODE == 'staging'
NAV = [(s, n) for s, n in NAV if DRAFT or not PAGES[s].get('hold')]   # pages on hold stay out of the live menu
WORDMARK = 'b<b>o</b>tformed'

LINKEDIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.8h4V21H3zM9.6 9.8h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.7 2.6 4.7 6V21h-4v-5c0-1.200 0-2.900-1.800-2.900s-2 1.400-2 2.800V21h-4z"/></svg>'
XLOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.8 3h3.100l-6.800 7.800L22 21h-6.200l-4.900-6.400L5.300 21H2.200l7.200-8.300L2 3h6.400l4.400 5.800zm-1.100 16.200h1.700L7.400 4.700H5.600z"/></svg>'


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\]\(([a-z][a-z0-9-]*)\)', r'](\1.html)', s)   # [text](page) links to a page of this site
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)


def markdown(text):
    """Small subset for the legal pages: # is skipped (the page adds it), ## and ### headings, paragraphs, - lists, links, bold."""
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.strip().split('\n')
        if lines[0].startswith('### '):
            out.append(f'<h3>{inline(lines[0][4:])}</h3>'); lines = lines[1:]
        elif lines[0].startswith('## '):
            out.append(f'<h2>{inline(lines[0][3:])}</h2>'); lines = lines[1:]
        elif lines[0].startswith('# '):
            lines = lines[1:]
        if not lines:
            continue
        if all(re.match(r'\d+\. ', l) for l in lines):
            out.append('<ol>' + ''.join('<li>' + inline(l.split('. ', 1)[1]) + '</li>' for l in lines) + '</ol>')
        elif all(l.startswith(('- ', '  ')) for l in lines):
            items = re.split(r'\n?- ', '\n'.join(lines))[1:]
            out.append('<ul>' + ''.join(f'<li>{inline(" ".join(i.split()))}</li>' for i in items) + '</ul>')
        else:
            out.append(f'<p>{inline(" ".join(lines))}</p>')
    return '\n'.join(out)


TOKEN = SITE['cloudflare_token']
# Visitors are counted on the live site only. Without a token nothing is loaded.
COUNT = f"""<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{TOKEN}"}}'></script>""" if TOKEN and not DRAFT else ''
COUNT_CSP = ("script-src 'self' https://static.cloudflareinsights.com; ", ' https://cloudflareinsights.com') if COUNT else ('', '')


def staged(text):
    # <!--hold--> blocks are staging only, <!--live--> blocks replace them
    drop = 'live' if DRAFT else 'hold'
    text = re.sub(rf'<!--{drop}-->.*?<!--/{drop}-->\n?', '', text, flags=re.S)
    return re.sub(r'<!--/?(hold|live)-->', '', text)


def counted(text):
    # The privacy notice follows the token, so it always matches what the site does.
    drop = 'nocount' if TOKEN else 'count'
    text = re.sub(rf'<!--{drop}-->.*?<!--/{drop}-->\n?', '', text, flags=re.S)
    return re.sub(r'<!--/?(no)?count-->', '', text)


def page(slug, p):
    file = 'index.html' if slug == 'home' else f'{slug}.html'
    url = BASE if slug == 'home' else BASE + file
    # The 404 page is served from any address, so its links must be absolute.
    prefix = BASE if slug == '404' else ''
    title = p['title'] if slug == 'home' else f"{p['title']} | Botformed"
    body = p.get('body', '')
    if 'md' in p:
        body = f'<article class="wrap prose page-top"><h1>{p["title"]}</h1>{markdown(staged(counted((ROOT / "_src" / "pages" / p["md"]).read_text())))}{p.get("after", "")}</article>'
    body = body.replace('[launch date]', SITE['launch_date']).replace('[legal date]', SITE['legal_date'])
    body = staged(body)
    nav = ''.join(f'<li><a href="{s}.html"{" aria-current=page" if s == slug else ""}>{n}</a></li>' for s, n in NAV)
    robots = '<meta name="robots" content="noindex, nofollow">' if DRAFT or slug == '404' else ''
    draft = '<aside class="draft" aria-label="Draft notice">Draft for review. Not the live site.</aside>' if DRAFT else ''
    legal = ''.join(f'<li><a href="{s}.html">{q["title"]}</a></li>' for s, q in PAGES.items() if q.get('legal'))
    e = lambda s: html.escape(html.unescape(s))
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; {COUNT_CSP[0]}connect-src https://api.web3forms.com{COUNT_CSP[1]}; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title>
<meta name="description" content="{e(p['desc'])}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Botformed">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/img/link-preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Botformed: {e(SITE['story'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@botformed">
<meta name="theme-color" content="#FDF3E8">
<link rel="icon" href="{prefix}favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<link rel="manifest" href="{prefix}site.webmanifest">
<link rel="preload" href="{prefix}assets/fonts/oxanium-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/site.js" defer></script>{'<script src="assets/map.js" defer></script>' if slug == "ai-rulings" else ""}
</head>
<body data-form-key="{SITE['web3forms_key']}">
<a class="skip" href="#main">Skip to the text</a>
{draft}
<header class="top"><div class="wrap">
<a class="wordmark" href="index.html" aria-label="Botformed, home page">{WORDMARK}</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{nav}<li><a class="btn small" href="contact.html">Contact</a></li></ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div><a class="wordmark" href="index.html" aria-label="Botformed, home page">{WORDMARK}</a>
<p>Botformed Inc., a Delaware corporation<br>Boston, Massachusetts<br><a href="mailto:info@botformed.com">info@botformed.com</a></p>
<ul class="social"><li><a href="https://www.linkedin.com/company/botformed/" rel="me noopener" aria-label="Botformed on LinkedIn">{LINKEDIN}<span>LinkedIn</span></a></li><li><a href="https://x.com/botformed" rel="me noopener" aria-label="Botformed on X">{XLOGO}<span>X</span></a></li></ul></div>
<nav aria-label="Footer"><ul>{''.join(f'<li><a href="{s}.html">{n}</a></li>' for s, n in NAV)}</ul>
<ul><li><a href="guides.html">Guides</a></li>{'<li><a href="newsletter.html">Newsletter</a></li>' if "newsletter" in PAGES else ""}<li><a href="what-to-expect.html">What to expect</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li>{legal}</ul></nav>
<p class="fine">Botformed is not a law firm. This site is general information, not legal advice, and using it does not make you a client. Please read the <a href="disclaimer.html">disclaimer</a> before you rely on anything here. The people in the illustrations are invented and the illustrations were made with AI. © 2026–2027 Botformed Inc.</p>
</div></footer>
{COUNT}
</body>
</html>
'''
    if prefix:
        doc = re.sub(r'href="((?!https?:|mailto:|#)[^"]+)"', rf'href="{BASE}\1"', doc)
    (OUT / file).write_text(re.sub(r'\n\n+', '\n', doc))
    return url, slug


if not DRAFT:
    PAGES = {s: p for s, p in PAGES.items() if not p.get('hold')}
urls = [page(s, p) for s, p in PAGES.items()]
listed = [u for u, s in urls if s != '404']
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc></url>\n' for u in listed) + '</urlset>\n')
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
print(f'{MODE}: {len(urls)} pages, form key {"set" if SITE["web3forms_key"] else "NOT set"}')
