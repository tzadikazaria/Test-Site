#!/usr/bin/env python3
"""Generates the V9 pages from one shared template so every page stays consistent."""
import os
from PIL import Image

import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DRAFTS = os.path.abspath(os.path.join(ROOT, '..', 'drafts-private'))  # unfinished pages live outside the public site
A = ROOT + '/assets/'

# ---------------------------------------------------------------- site settings
# Absolute address of the published site (needed for Open Graph previews). Include the trailing slash.
# Override at build time:  SITE_URL=https://yourname.github.io/PortfolioV9/ python3 tools/build_v9.py
SITE_URL = os.environ.get('SITE_URL', 'https://tzadikazaria.com/')


# ---------------------------------------------------------------- SEO data (plain text; escaped where it is written into HTML)
import html as _html, json, datetime
esc = lambda t: _html.escape(t, quote=True)
BUILD_DATE = datetime.date.today().isoformat()
LINKEDIN = 'https://www.linkedin.com/in/tzadik-azaria'
SEO = {
    'home': dict(title='Tzadik Azaria | Digital, Brand & Graphic Designer in Israel',
                 desc='Portfolio of Tzadik Azaria (צדיק עזריה), a digital, brand and graphic designer in Israel: visual identities, digital campaigns, e-commerce visuals and app UI.',
                 alt='Three campaign posts: a Tax Free promotion, a skincare tube ad and a cleansing mousse ad'),
    'about': dict(title='About Tzadik Azaria (צדיק עזריה) | Digital & Visual Designer',
                  desc='Tzadik Azaria (צדיק עזריה) is a digital and visual designer in Israel with in-house and freelance experience in branding, e-commerce, campaigns and print.',
                  alt='Three campaign posts: a Tax Free promotion, a skincare tube ad and a cleansing mousse ad'),
    'campaign': dict(title='Digital Campaign Design for Beauty Brands | Tzadik Azaria',
                     desc='Digital campaign design by Tzadik Azaria: social posts, story ads, newsletters and web banners for beauty and lifestyle brands, created for Fine Rituals.',
                     alt='Three campaign posts: Tax Free, a serum product ad and a Mega Mystery Box offer'),
    'marketplace': dict(title='E-commerce Product Visuals for Marketplaces | Tzadik Azaria',
                        desc='E-commerce design by Tzadik Azaria: product listing visuals, benefit icons and infographics for beauty and wellness brands on Asian marketplaces.',
                        alt='Three product listing visuals: a skincare tube, a lipstick benefits layout and a razor handle feature'),
    'hatachana': dict(title='Hatachana: Brand Identity & App Concept | Tzadik Azaria',
                      desc='Academic concept by Tzadik Azaria: brand identity, character illustrations and a mobile app for guided tours of Tel Aviv’s Central Bus Station.',
                      alt='Hatachana tour app screens beside an illustrated urban explorer holding a camera'),
    'sambusak': dict(title='Give Me Sambusak: Brand Identity & Packaging | Tzadik Azaria',
                     desc='Academic concept by Tzadik Azaria: a street-food brand identity applied to packaging, a physical stand and a self-ordering interface.',
                     alt='Give Me Sambusak paper bag, box, wrapping paper and cup'),
    'vinoguard': dict(title='VinoGuard: Smart Wine Stopper, Brand & App | Tzadik Azaria',
                      desc='Academic concept (2023) by Tzadik Azaria: VinoGuard, a smart wine stopper with a companion app and brand identity. Graduation project in Visual Communication.',
                      alt='VinoGuard wine stopper, companion app screens and an open wine booklet'),
}
PERSON = {'@type': 'Person', '@id': SITE_URL + '#person', 'name': 'Tzadik Azaria', 'alternateName': 'צדיק עזריה', 'url': SITE_URL,
          'jobTitle': 'Digital Designer', 'description': 'Digital, brand and graphic designer based in Israel.',
          'address': {'@type': 'PostalAddress', 'addressCountry': 'IL'},
          'knowsAbout': ['Brand identity design', 'Graphic design', 'Digital campaign design', 'E-commerce design', 'UI design', 'Packaging design'],
          'knowsLanguage': ['he', 'en'], 'sameAs': [LINKEDIN],
          'alumniOf': {'@type': 'EducationalOrganization', 'name': 'ORT Hermelin College'}}
WEBSITE = {'@type': 'WebSite', '@id': SITE_URL + '#website', 'url': SITE_URL, 'name': 'Tzadik Azaria',
           'alternateName': 'Tzadik Azaria Digital Design Portfolio', 'inLanguage': 'en',
           'description': 'Portfolio of Tzadik Azaria, a digital, brand and graphic designer in Israel.', 'publisher': {'@id': SITE_URL + '#person'}}
def ld_script(graph):
    data = {'@context': 'https://schema.org', '@graph': graph}
    txt = json.dumps(data, ensure_ascii=False, indent=1).replace('</', '<\\/')
    json.loads(txt)  # must stay valid
    return f'<script type="application/ld+json">{txt}</script>'
def crumbs(name, url):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE_URL},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': url}]}
def ld_home():
    S = SEO['home']
    return ld_script([WEBSITE, PERSON, {'@type': 'WebPage', '@id': SITE_URL + '#webpage', 'url': SITE_URL, 'name': S['title'], 'description': S['desc'],
        'inLanguage': 'en', 'isPartOf': {'@id': SITE_URL + '#website'}, 'about': {'@id': SITE_URL + '#person'},
        'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE_URL + 'assets/og/og-home.jpg', 'width': 1200, 'height': 630}}])
def ld_about():
    S = SEO['about']; u = SITE_URL + 'about.html'
    return ld_script([WEBSITE, PERSON, {'@type': 'ProfilePage', '@id': u + '#profilepage', 'url': u, 'name': S['title'], 'description': S['desc'],
        'inLanguage': 'en', 'dateModified': BUILD_DATE, 'isPartOf': {'@id': SITE_URL + '#website'}, 'mainEntity': {'@id': SITE_URL + '#person'},
        'breadcrumb': {'@id': u + '#breadcrumb'}}, dict(crumbs('About', u), **{'@id': u + '#breadcrumb'})])
def ld_project(pr):
    S = SEO[pr['slug']]; u = SITE_URL + pr['slug'] + '.html'; name = _html.unescape(pr['short'])
    work = {'@type': 'CreativeWork', '@id': u + '#work', 'name': name, 'url': u, 'mainEntityOfPage': u, 'description': S['desc'],
            'image': SITE_URL + 'assets/og/og-' + pr['slug'] + '.jpg', 'creator': {'@id': SITE_URL + '#person'},
            'isPartOf': {'@id': SITE_URL + '#website'}, 'keywords': [k.strip() for k in _html.unescape(pr['tag']).split('·')]}
    if pr['slug'] == 'vinoguard': work['dateCreated'] = '2023'
    return ld_script([WEBSITE, PERSON, work, crumbs(name, u)])
INDEXMETA = '<meta name="robots" content="index,follow,max-image-preview:large">'
LEGACY = {  # unverified guesses at common Wix paths -> new address. Replace with the real list of old Wix URLs (see SEO-AND-WIX-MIGRATION.md)
    'contact': SITE_URL + '#contact', 'projects': SITE_URL + '#work', 'portfolio': SITE_URL + '#work', 'work': SITE_URL + '#work', 'about-me': SITE_URL + 'about.html',
}

# ---------------------------------------------------------------- helpers
def dims(name):
    with Image.open(A + name + '.webp') as im:
        return im.size

def img(name, alt, sizes='(max-width:700px) 92vw, 50vw', eager=False, cls=''):
    w, h = dims(name)
    ss = []
    for v in (480, 960):
        if os.path.exists(A + f'{name}-{v}.webp') and v < w:
            ss.append(f'assets/{name}-{v}.webp {v}w')
    ss.append(f'assets/{name}.webp {w}w')
    srcset = ', '.join(ss)
    load = 'loading="eager"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img src="assets/{name}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}"{c} {load} decoding="async">')

FULL = {'vinoguard-product-drawing','vinoguard-brand-sheet','vinoguard-flow','vinoguard-ui-detail','campaign-07','campaign-13','marketplace-01','marketplace-18','marketplace-05','marketplace-17','hatachana-board-type','hatachana-board-comp','hatachana-web','hatachana-laptop','sambusak-01'}

def fig(name, alt, cap=None, num=None, sizes=None, zoom=True, style='', eager=False):
    sz = sizes or '(max-width:700px) 92vw, 40vw'
    im = img(name, alt, sz, eager)
    inner = im
    c = ''
    full = (f'<a class="fullview" href="assets/{name}.webp" target="_blank" rel="noopener" aria-label="Open full-size image of {cap or alt} in a new tab">Full size ↗</a>'
            if name in FULL else '')
    if cap or full:
        n = f'<b>{num}</b>' if num else ''
        c = f'<figcaption>{n}<span>{cap or ""}</span>{full}</figcaption>'
    st = f' style="{style}"' if style else ''
    return f'<figure class="fg"{st}>{inner}{c}</figure>'

def note(label, text, n=None):
    num = f'<b>{n}</b> ' if n else ''
    return (f'<div class="note wrap"><p class="lab">{num}{label}</p><p class="txt">{text}</p></div>')

def gal(figs, n=3, bg=None, cls='', wide=False):
    body = f'<div class="gal n{n} {cls}">' + ''.join(figs) + '</div>'
    if bg:
        return f'<div class="panel {"wide" if wide else "wrap"}" style="--bg:{bg}">{body}</div>'
    return f'<div class="{"wide" if wide else "wrap"}">{body}</div>'


def band(num, label, text, inner, bg='#F5F5F7', mode='side', dark=False, cls=''):
    """Full-bleed colour band. mode 'side': sticky text column + large images. mode 'top': text row above a wide gallery."""
    lab = f'<p class="lab"><b>{num}</b>{label}</p>' if label else ''
    txt = f'<p class="txt">{text}</p>' if text else ''
    head_ = f'<div class="band-txt">{lab}{txt}</div>' if (label or text) else ''
    d = ' dark' if dark else ''
    return (f'<section class="band {mode}{d} {cls}" style="--bg:{bg}"><div class="band-in">{head_}<div class="band-body">{inner}</div></div></section>')

def g(figs, n=3, cls=''):
    return f'<div class="gal n{n} {cls}">' + ''.join(figs) + '</div>'

# ---------------------------------------------------------------- shared chrome
def head(title, desc, body_class, robots='', og=None, home=False, page='', ogalt='', ld='', ptype='website'):
    canon = f'<link rel="canonical" href="{SITE_URL}{page}"><meta property="og:url" content="{SITE_URL}{page}"><meta property="og:site_name" content="Tzadik Azaria">' if (page is not None and not robots) else ''
    ogm = ''
    if og:
        ogalt = ogalt or 'Selected work by Tzadik Azaria'
        ogm = (f'<meta property="og:type" content="{ptype}"><meta property="og:locale" content="en_US"><meta property="og:image" content="{SITE_URL}assets/og/{og}.jpg">'
               f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
               f'<meta property="og:image:alt" content="{ogalt}">'
               f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}">'
               f'<meta name="twitter:image" content="{SITE_URL}assets/og/{og}.jpg"><meta name="twitter:image:alt" content="{ogalt}">')
    return f'''<!doctype html><html lang="en" id="top"><head><meta charset="utf-8"><script>if(!('CSSViewTransitionRule' in window)){{var r=document.documentElement;r.classList.add('vtf');try{{if(sessionStorage.getItem('tz-pt')){{sessionStorage.removeItem('tz-pt');r.classList.add('vtf-in')}}}}catch(e){{}}}}</script><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#F5F5F7"><meta name="description" content="{desc}">{robots or INDEXMETA}{canon}<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">{ogm}<title>{title}</title><link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" href="favicon-tz-light.svg" type="image/svg+xml" media="(prefers-color-scheme: light)"><link rel="icon" href="favicon-tz-dark.svg" type="image/svg+xml" media="(prefers-color-scheme: dark)"><link rel="icon" href="favicon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="apple-touch-icon-v94.png"><link rel="preload" href="assets/fonts/saira-var.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/instrument-sans-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/instrument-sans-500.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="theme.css"><link rel="stylesheet" href="v9.css"><script src="app.js" defer></script>{ANALYTICS if not robots else ""}{ld}</head><body class="{body_class}"><a class="skip" href="#main">Skip to content</a>
'''

def header(current):
    def cur(k):
        if k == current:
            return ' aria-current="page"'
        # project pages: the Projects link marks the section the visitor is in
        return ' aria-current="true"' if (current == 'section' and k == 'work') else ''
    return f'''<header class="site-header" id="siteheader"><div class="hdr"><a class="brand" href="index.html" aria-label="Tzadik Azaria — home"><svg class="logo" role="img" aria-label="Tzadik" viewBox="0 0 117 35" fill="currentColor" xmlns="http://www.w3.org/2000/svg"> <path d="M37.1564 4.64562L37.1545 4.65131L28.2211 28.5096H32.526L30.4352 34.5H19.3094L21.0225 29.9664L24.1695 21.6005L25.112 19.0617L25.1129 19.0589L29.9721 6.03693H21.3063V0H38.8818L37.1564 4.64562Z" /> <path d="M19.3892 5.90406H12.797V34.4943H6.59402V5.90406H0V0.000949054H19.3892V5.90406Z" /> <path fill-rule="evenodd" clip-rule="evenodd" d="M49.2473 0.000949054H51.3106L64.2339 34.4943H57.5146L54.563 26.5631H42.8536L39.9011 34.4943H33.1799L46.1534 0.000949054H48.2233L48.7368 0L49.2473 0.000949054ZM45.0649 20.622H52.3593L48.7235 10.8401L45.0649 20.622Z" /> <path d="M102.191 9.38994L108.365 0.000949054H116.034L104.317 17.2861L116.101 34.4943H108.37L102.191 25.1822V34.4943H95.9863V0.000949054H102.191V9.38994Z" /> <path d="M92.5897 34.4934H86.3867V0H92.5897V34.4934Z" /> <path fill-rule="evenodd" clip-rule="evenodd" d="M65.9497 0.00474527C69.5105 0.00483633 72.6817 0.639252 75.3492 1.93512C81.1321 4.70135 84.0614 10.2331 84.0615 17.2946C84.0615 17.7243 84.0494 18.1661 84.0245 18.5977L84.0235 18.6214L84.0207 18.6451L83.9941 19.0295C83.9836 19.1686 83.9687 19.3233 83.9523 19.467C83.7431 21.7793 83.1843 23.9159 82.2687 25.8114L82.2621 25.8238L82.2573 25.8361L81.9954 26.3334C81.9095 26.4908 81.8259 26.6386 81.7524 26.77L81.1422 27.8623H81.0406C79.8883 29.4922 78.4177 30.8483 76.657 31.9005L76.6465 31.9062L76.0543 32.2403C75.45 32.5647 74.8076 32.8605 74.1249 33.1144L74.1239 33.1134C73.0869 33.5118 71.9676 33.8349 70.7795 34.0568L70.5859 34.0938H67.3221L66.8077 32.6987L66.5401 31.9765L57.4102 7.74333L57.4083 7.73858L56.2514 4.64467L56.2504 4.64372L54.5174 0.00474527H65.9497ZM68.293 19.0523L68.2939 19.056L69.2363 21.5948L71.5425 27.7266C71.8018 27.6319 72.0504 27.5306 72.2875 27.421L72.2951 27.4172C72.9233 27.1299 73.4905 26.789 74.0157 26.4008C74.6381 25.9278 75.1645 25.4215 75.5997 24.8586L75.6007 24.8576C75.7712 24.6373 75.9121 24.4431 76.0268 24.2607L76.0391 24.2426L76.0505 24.2236C76.9368 22.8759 77.5154 21.1668 77.7123 19.0646L77.7161 19.0285L77.7199 18.9934C77.7447 18.7997 77.7624 18.5925 77.7712 18.3841L77.7731 18.3367L77.7778 18.2902C77.8022 18.0079 77.8034 17.7005 77.8034 17.2946C77.8034 13.8413 76.9242 11.2344 75.3985 9.426C73.9038 7.6545 71.5868 6.41146 68.2047 6.03124H63.4366L68.293 19.0523Z" /> </svg> </a><nav class="nav" id="navigation" aria-label="Main navigation"><div class="nav-main"><a href="index.html#work"{cur('work')}>Projects</a><a href="about.html"{cur('about')}>About</a><a href="#contact">Contact</a></div><div class="nav-side"><a class="pill" href="assets/TzadikAzaria_CV.pdf" download="Tzadik-Azaria-CV.pdf">Download CV</a></div></nav><button class="menu-toggle" aria-expanded="false" aria-controls="navigation">Menu</button></div></header>
'''

FOOTER = '''<footer class="footer" id="contact"><div class="wrap fc">
<p class="fstatus">Open to full-time opportunities</p>
<p class="footer-title">Let’s work <em>together.</em></p>
<a class="footer-cta" href="mailto:tzadikazaria@gmail.com">Get in touch <span aria-hidden="true">↗</span></a>
<p class="mail"><a href="mailto:tzadikazaria@gmail.com">tzadikazaria@gmail.com</a><button class="copy" type="button" data-copy="tzadikazaria@gmail.com" aria-label="Copy email address">Copy</button></p>
<ul class="flinks"><li><a href="https://www.linkedin.com/in/tzadik-azaria" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a></li><li><a href="assets/TzadikAzaria_CV.pdf" download="Tzadik-Azaria-CV.pdf">Download CV ↓</a></li><li><a href="index.html#work">Projects</a></li><li><a href="about.html">About</a></li><li><a href="#top">Back to top ↑</a></li></ul>
<p class="fcopy">© 2026 Tzadik Azaria</p></div></footer></body></html>'''

# ---------------------------------------------------------------- projects
PROJECTS = [
    dict(slug='campaign', n='01', title='Campaign &amp; <em>digital design.</em>', short='Campaign &amp; Digital Design',
         kind='real', kind_label='Commercial work', bg='#171719',
         cat='Commercial design', tag='Campaigns · Social · Email · Banners',
         blurb='Multi-channel creative across social, web, email and paid media for beauty and lifestyle brands.',
         desc='Commercial campaign and promotional visuals for beauty and wellness brands, designed for social, web, email and banners.',
         lead='Multi-channel creative across social, web, email and paid media for beauty and lifestyle brands.',
         detail='Commercial work for the boutique retailer Fine Rituals, designed for social, web, email and paid media. The featured products belong to different brands.',
         meta=[('Work', 'Commercial'), ('Store', 'Fine Rituals (OG Global Import)'), ('Formats', 'Social · Web · Email · Paid'), ('Platforms', 'Meta Ads · Google Ads · Flashy')]),
    dict(slug='marketplace', n='02', title='Marketplace<br><em>product visuals.</em>', short='Marketplace Product Visuals',
         kind='real', kind_label='Commercial work', bg='#E8E4DE',
         cat='E-commerce systems', tag='E-commerce · Infographics · Systems',
         blurb='Scalable product-listing systems designed to communicate benefits quickly across multiple beauty and wellness brands.',
         desc='Product listing visuals for beauty and wellness brands on Asian e-commerce marketplaces.',
         lead='Designing scalable product visuals for beauty and wellness brands across Asian e-commerce marketplaces, turning product benefits into clear, consistent listing systems.',
         detail='Benefits, product photography and usage information organized into layouts that stay clear at different sizes.',
         meta=[('Role', 'Digital & visual designer'), ('Focus', 'Scalable listings'), ('Markets', 'Asia / E-commerce'), ('Output', 'Product visual systems')]),
    dict(slug='hatachana', n='03', title='Hatachana', short='Hatachana',
         kind='acad', kind_label='Academic concept', bg='#ECBA40',
         cat='Brand + mobile experience', tag='Identity · Illustration · Mobile UI',
         blurb='Brand identity and digital experience for guided tours inside Tel Aviv’s Central Bus Station.',
         desc='Academic concept: an identity, character illustrations and a mobile app for guided tours of Tel Aviv’s Central Bus Station.',
         lead='Brand identity and digital experience for guided tours inside Tel Aviv’s Central Bus Station.',
         detail='Hatachana is Hebrew for “the station”. The concept presents the Central Bus Station as a place to explore through guided tours. A yellow, black and white palette and illustrated explorer characters carry from the identity into the app.',
         meta=[('Project', 'Academic concept'), ('Deliverables', 'Identity · Illustration · Iconography · Mobile app'), ('Subject', 'Tel Aviv Central Bus Station')]),
    dict(slug='sambusak', n='04', title='Give Me<br><em>Sambusak.</em>', short='Give Me Sambusak',
         kind='acad', kind_label='Academic concept', bg='#DDDADF',
         cat='Brand experience', tag='Identity · Packaging · Spatial',
         blurb='A playful street-food identity spanning packaging, spatial design and a self-ordering experience.',
         desc='Academic concept: a street-food identity applied to packaging, a physical stand and a self-ordering interface.',
         lead='A playful street-food identity spanning packaging, spatial design and a self-ordering experience.',
         detail='Hebrew lettering, playful food icons and a bright palette carry one character from takeaway packaging to environmental graphics and a digital ordering interface.',
         meta=[('Project', 'Academic concept'), ('Scope', 'Identity · Packaging · Space · UI'), ('Subject', 'Street food'), ('Digital', 'Self-ordering flow')]),
    dict(slug='vinoguard', n='05', title='VinoGuard', short='VinoGuard',
         kind='acad', kind_label='Academic concept', bg='#6C073C',
         cat='Brand & product experience', tag='Identity · Product · App · Packaging',
         blurb='A conceptual smart wine preservation system combining brand identity, physical product design and a connected digital experience.',
         desc='Academic concept (2023): VinoGuard, a smart wine stopper, companion app and brand identity. Graduation project in Visual Communication.',
         lead='A smarter way to preserve wine. VinoGuard is a conceptual smart wine preservation system that brings together a connected wine stopper, a companion mobile app and a cohesive brand identity. Developed as my graduation project, it explores how technology and design can make wine preservation more accessible to everyday wine enthusiasts.',
         detail='',
         meta=[('Project', 'Graduation project · Academic concept'), ('Year', '2023'), ('Role', 'Designer'), ('Scope', 'Research · Brand identity · Product concept · 3D modelling · UX/UI · Packaging')]),
]
BY = {p['slug']: p for p in PROJECTS}

# thumbnails for the "next project" card
NEXT_THUMB = {
    'campaign': ('#171719', 'campaign-04', 'Fine Rituals Tax Free campaign'),
    'marketplace': ('#E8E4DE', 'marketplace-09', 'Beauty product listing with benefit icons'),
    'hatachana': ('#ECBA40', 'hatachana-00', 'Hatachana identity and app overview'),
    'sambusak': ('#DDDADF', 'home-07-cut', 'Give Me Sambusak packaging'),
    'vinoguard': ('#E4DEDA', 'vinoguard-app-list', 'VinoGuard companion app'),
}

# ---------------------------------------------------------------- case-study body per project
def cover(bg, ar, inner, cls=''):
    return f'<div class="cover {cls}" style="--bg:{bg};--ar:{ar}">{inner}</div>'

def M(*items, cls=''):
    """12-column editorial grid. items are fig() strings."""
    return f'<div class="mx {cls}">' + ''.join(items) + '</div>'

def F(name, alt, cap, cols, row=None, pct=40, num=None, extra=''):
    st = f'grid-column:{cols};' + (f'grid-row:{row};' if row else '') + extra
    return fig(name, alt, cap, num, sizes=f'(max-width:700px) 92vw, {pct}vw', style=st)

def sec(num, label, heading, text, body='', mode='top', extra=''):
    """White editorial section: small heading + paragraph, images beside or below."""
    mode = mode if body else 'text'
    paras = ''.join(f'<p>{t}</p>' for t in ([text] if isinstance(text, str) else text) if t)
    t = (f'<div class="sx-t"><p class="lab"><b>{num}</b>{label}</p>{'<h2>'+heading+'</h2>' if heading else ''}{paras}{extra}</div>')
    bb = f'<div class="sx-b">{body}</div>' if body else ''
    return f'<section class="sx {mode}"><div class="sx-in">{t}{bb}</div></section>'

def duo(a, c):
    """Two short text blocks side by side in one section (avoids stacked text-only sections)."""
    def blk(num, label, heading, text):
        paras = ''.join(f'<p>{t}</p>' for t in ([text] if isinstance(text, str) else text) if t)
        return f'<div class="sx-t"><p class="lab"><b>{num}</b>{label}</p><h2>{heading}</h2>{paras}</div>'
    return f'<section class="sx text duo"><div class="sx-in">{blk(*a)}{blk(*c)}</div></section>'

def steps(items, cls=''):
    li = ''.join(f'<li><b>{n:02d}</b><strong>{t}</strong>' + (f'<span>{d}</span>' if d else '') + '</li>' for n, (t, d) in enumerate(items, 1))
    return f'<ol class="steps {cls}">{li}</ol>'

def outs(items):
    li = ''.join(f'<li><strong>{t}</strong>' + (f'<span>{d}</span>' if d else '') + '</li>' for t, d in items)
    return f'<ul class="outs">{li}</ul>'

def sw(items, cls=''):
    li = ''.join(f'<li><i style="background:{h}"></i><b>{n}</b><span>{h}</span></li>' for n, h in items)
    return f'<ul class="sw {cls}">{li}</ul>'

def ph(label, ar='1.6', n=1):
    """Marked placeholder for an original image that has not been supplied yet."""
    return ''.join(f'<div class="ph" style="--ar:{ar}" role="img" aria-label="Image needed: {label}"><span><b>Image needed</b>{label}</span></div>' for _ in range(n))

def chips(items):
    return '<ul class="chips">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'

# ---------------------------------------------------------------- V9.22 simple case-study system
# One text block (heading left, copy right) + one image group: a single large image, or a justified
# row where every image shares the same height. Nothing else.
def Z(name, alt, cap=None, crop_ar=None):
    """One zoomable image (opens the lightbox)."""
    im = img(name, alt, '(max-width:700px) 92vw, 60vw')
    return (f'<button class="zm" type="button" data-full="assets/{name}.webp" aria-label="View larger: {(cap or alt).replace(chr(34), "")}">{im}</button>')

def _cap(cap):
    return f'<figcaption>{cap}</figcaption>' if cap else ''

def S(name, alt, cap=None, maxw=None):
    """A single large image, never scaled above its own pixel width."""
    w, h = dims(name)
    mw = min(w, maxw) if maxw else w
    return f'<figure class="one" style="max-width:{mw}px">{Z(name, alt, cap)}{_cap(cap)}</figure>'

def R(items, maxh=None, kind=''):
    """Justified row: images share one height, the gap is constant. items: (name, alt, cap[, aspect-override])."""
    figs, ar_sum, nat = [], 0.0, 0
    for it in items:
        name, alt, cap = it[0], it[1], it[2]
        w, h = dims(name)
        ar = it[3] if len(it) > 3 else w / h
        ar_sum += ar
        nat += w if len(it) <= 3 else min(w, h * ar)
        crop = ' crop' if len(it) > 3 else ''
        sty = f'flex:{ar:.4f} 1 0;--ar:{ar:.4f}'
        figs.append(f'<figure class="{crop.strip()}" style="{sty}">{Z(name, alt, cap)}{_cap(cap)}</figure>')
    mh = f'--maxh:{maxh}px;' if maxh else ''
    k = f' {kind}' if kind else ''
    scroll = ' tabindex="0" role="group" aria-label="Screens, scroll sideways"' if kind.startswith('rph') and len(items) >= 3 else ''
    return f'<div class="row{k}" style="--n:{len(items)};--sum:{ar_sum:.4f};--nat:{nat};{mh}"{scroll}>' + ''.join(figs) + '</div>'

def C(items, per=None):
    """Newsletters at their own natural proportions and one shared scale, top-aligned (heights differ naturally)."""
    figs = []
    for name, alt, cap in items:
        w, h = dims(name)
        figs.append(f'<figure style="--w:{w}">{Z(name, alt, cap)}{_cap(cap)}</figure>')
    return '<div class="nls">' + ''.join(figs) + '</div>'

def G(*blocks):
    return '<div class="ig rz">' + ''.join(blocks) + '</div>'

def T(heading, text, extra=''):
    paras = ''.join(f'<p>{t}</p>' for t in ([text] if isinstance(text, str) else text) if t)
    h = f'<h2>{heading}</h2>' if heading else ''
    return f'<section class="tx rz"><div class="tx-in">{h}<div class="tx-b">{paras}{extra}</div></div></section>'

def BD(inner, tone='stone'):
    """No board: artwork sits directly on the page."""
    return inner

def deflist(items):
    return '<dl class="dl">' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>'

def body_campaign():
    out = []
    out.append(cover('#fff', '2.05', '<div class="trio">'
               + img('campaign-04', 'Fine Rituals Tax Free campaign', '(max-width:700px) 40vw, 26vw', True)
               + img('campaign-01', 'Beauty serum product campaign', '(max-width:700px) 40vw, 26vw', True)
               + img('campaign-03', 'Fine Rituals Mystery Box campaign', '(max-width:700px) 40vw, 26vw', True)
               + '</div>'))
    out.append(T('Different brands, across digital channels.',
        ['Fine Rituals was OG Global Import’s Israeli online retail store, a boutique beauty and lifestyle retailer carrying several brands, each with its own products, audiences and visual identity. I designed digital campaigns, social media assets, newsletters and website visuals for this retail activity, promoting those products for launches, sales and brand-awareness moments.',
         'Each piece had to work on the website, social, paid media and email without losing its core visual idea. The brand identities of the featured products are not my work; the layouts, adaptations and campaign assets are.',
         'I worked on the visual design and production of campaign creative, adapting each idea for e-commerce, social, paid media and email, alongside marketing, sales and operations.']))
    out.append(T('Flame Sale.', 'The Flame Sale was laid out as a website banner, a social post, a story ad and a newsletter. The same dark red look carries across every format. The newsletter is shown in full further down.'))
    out.append(G(S('campaign-08', 'Flame Sale website banner', 'Website banner'),
                 R([('campaign-09', 'Flame Sale social campaign', 'Social post'), ('campaign-29', 'Flame Sale story ad in the Instagram interface', 'Story ad, as shown in Instagram')])))
    out.append(T('A flexible visual language.',
        ['Offers, launches and awareness posts share a simple structure: one product or portrait as the focus, a short message, and a clear offer. The layout flexes to fit each product and brand.',
         'Product-in-use shots, hero visuals and bundle offers were adapted to different formats, including a Yom Ha’atzmaut post and a web and commerce piece. Holiday promotions were laid out as both square and vertical versions of the same design.']))
    out.append(G(R([('campaign-16', 'Cleansing mousse campaign — pink product composition', 'Cleansing mousse'), ('campaign-02', 'Plenaire skincare promotional design', 'Plenaire skincare'), ('campaign-20', 'Fine Rituals candle campaign — green composition', 'Candle campaign')]),
                 R([('campaign-14', 'Skincare campaign — product in use', 'Product in use'), ('campaign-11', 'Beauty serum hero visual', 'Product-led hero'), ('campaign-23', 'Signature skincare bundle campaign', 'Product bundle')]),
                 S('campaign-27', 'Three holiday promotions, each shown as a square and a vertical layout', 'Three holiday promotions, each as a square and a vertical layout')))
    out.append(T('The White Holiday, and story ads.', 'The White Holiday was a three-story series, each story with its own offer: up to 25% on selected collections, 20% on home products, and 15% on skincare and fragrance. A product group, a candle close-up and a portrait share one layout and one type treatment. Below, more story creative as it appears in Instagram, each with a Shop now button.'))
    out.append(G(S('campaign-26', 'The White Holiday story series shown as three Instagram story ads', 'The White Holiday — story series as shown in Instagram'),
                 R([('campaign-38-2', 'Candle story ad with a Shop now button', 'Candle'), ('campaign-42-2', 'Skincare jar story ad with a Shop now button', 'Skincare'), ('campaign-36-2', 'Skincare gift story ad with a Shop now button', 'Skincare gift')], maxh=760, kind='rph')))
    out.append(T('Social, web and paid.', 'Campaign creative sat inside the online store as homepage banners, promotional graphics and product pages, and in the social feed as posts and stories.'))
    out.append(G(R([('campaign-06', 'Website product page shown on a laptop', 'Website product page'), ('campaign-35', 'Instagram profile grid and a promotional story shown on two phones', 'Social feed and campaign post')])))
    out.append(T('The campaign, in the inbox.',
        ['Newsletters carry the same campaign language into a direct channel for launches and promotions. The layouts are single-column: a header, a hero visual, then offer or product blocks with clear shop buttons. Some add customer reviews and an Instagram strip.',
         'The newsletters use Hebrew copy set right to left, and are shown here as a small gallery in full length. Select any newsletter to open it larger.']))
    out.append(G(C([('campaign-07', 'Flame Sale newsletter, full layout', 'Flame Sale'), ('campaign-13', 'Skincare newsletter, full layout', 'Skincare'), ('campaign-nl-site', 'Fine Rituals newsletter announcing the new website, with a gift promotion', 'New website'), ('campaign-nl-taxfree', 'Tax Free campaign newsletter with four bundles, reviews and an Instagram strip', 'Tax Free'), ('campaign-nl-mystery', 'The Mystery Box newsletter with the box offer, bundles, reviews and an Instagram strip', 'Mystery Box')]),
                 R([('campaign-15', 'Skincare supporting campaign imagery', None), ('campaign-17', 'Beauty promotional campaign on red', None), ('campaign-21', 'Fine Rituals beauty promotion', None)])))
    out.append(T('What the work covered.', 'Promotional posts and stories, banners and product-page graphics, newsletter layouts, and creative assets prepared for Meta Ads, Google Ads and Flashy. I also took part in newsletter scheduling and automation setup.'))
    return out

def body_marketplace():
    out = []
    out.append(cover('#fff', '2.05', '<div class="trio flat">'
               + img('marketplace-09', 'Beauty product listing with benefit icons', '(max-width:700px) 40vw, 26vw', True)
               + img('marketplace-02', 'Lip product benefit listing', '(max-width:700px) 40vw, 26vw', True)
               + img('marketplace-11', 'Razor product visual', '(max-width:700px) 40vw, 26vw', True)
               + '</div>'))
    out.append(T('Clear fast. Consistent everywhere.',
        ['This work was part of OG Global Import’s international e-commerce operations across Asian markets, where beauty and wellness brands were sold through several marketplaces. It is separate from Fine Rituals, OG Global Import’s Israeli online store. Each marketplace needed product visuals that explained the benefits quickly and clearly, often in limited space and with different image requirements.',
         'The challenge was a scalable visual system that adapts to different brands and product types while staying consistent, informative and on-brand. My work covers the listing visuals, not the brands’ own identities.',
         'I designed the icons and the listing images, and prepared them for each platform.'],
        deflist([('Icon library', 'Product-benefit icons, each communicating a single claim in one visual language.'), ('Scalable system', 'The same icon style applied across product categories for coherence.'),
                 ('Photography integration', 'Full listing images that combine icons with product photography.'), ('Platform delivery', 'Sized and formatted to each platform’s requirements across several Asian markets.')])))
    out.append(T('One icon. One message.', 'Each icon is a thin line drawing in a circle and carries one claim, from hydrating and long-lasting to vegan and cruelty-free. The shared frame keeps them consistent across categories, and keeps listings easy to scan.'))
    out.append(G(S('marketplace-01', 'Set of benefit icons with labels')))
    out.append(T('Same logic. New product.', 'Each family follows the same order: ingredients explained first, then benefits, then the product in context. The structure stays fixed, while photography, colour and tone change with the product.'))
    out.append(G(R([('marketplace-03', 'Mascara ingredient benefit layout', 'Ingredients — mascara'), ('marketplace-14', 'Eyeliner ingredient benefit layout', 'Ingredients — eyeliner'), ('marketplace-16', 'Skincare active ingredient visual', 'Ingredients — skincare')]),
                 R([('marketplace-02', 'Lipstick benefit listing', 'Benefits — lipstick'), ('marketplace-09', 'Deodorant balm benefit listing', 'Benefits — deodorant'), ('marketplace-19', 'Skincare benefits layout with portrait photography', 'Benefits — skincare')]),
                 R([('marketplace-05', 'Deodorant ingredient and benefit layout on stone', 'In context — ingredient story'), ('marketplace-17', 'Deodorant held in warm light', 'In context — product photography')])))
    out.append(T('Hero. Benefits. Usage.', 'A listing set opens with the product, explains what makes it different through icons and short claims, then shows it in use. The razor set shows the full sequence, with supporting visuals for detail and sustainability.'))
    out.append(G(R([('marketplace-06', 'Razor hero product image', 'Hero — the product first'), ('marketplace-12', 'Razor feature overview with icons', 'Benefits — features as icons'), ('marketplace-08', 'Razor usage demonstration', 'Usage — shown in use')]),
                 R([('marketplace-11', 'Razor handle detail', 'Hero — handle detail'), ('marketplace-04', 'Razor refills with sustainability icons', 'Benefits — refills and sustainability')])))
    out.append(T('One system. Several platforms.', 'The visual language stays the same while sizes, hierarchy and the amount of information change to suit each platform’s requirements. Keeping the layouts modular makes them easier to localise and to reuse for new products.'))
    out.append(G(S('marketplace-18', 'Eyeliner thin and flat applicator comparison', 'Another category, same layout logic', maxw=900)))
    return out

def body_hatachana():
    out = []
    out.append(cover('#fff', '2.165', '<div class="full">' + img('hatachana-00', 'Hatachana identity and app overview', '100vw', True) + '</div>', 'fullimg'))
    out.append(T('From curiosity to a guided visit.',
        ['Tel Aviv’s Central Bus Station has become an attraction for people interested in unusual and abandoned urban spaces. The challenge was to turn that curiosity into a guided experience that feels safe, accessible and easy to navigate.',
         'The brief called for a visual identity and a mobile app that lets users discover tours, view details and register for a guided visit.']))
    out.append(T('Industrial, but approachable.',
        ['The identity balances the raw, urban character of the station with a clear, approachable digital system. Industrial neutrals set the atmosphere, while a strong yellow adds visibility, guidance and a sense of movement through the space.',
         'A bold Hebrew wordmark is paired with a compact icon, built to move between physical and digital applications. The type scale has two heading sizes (24 and 20 px) and two text sizes (14 and 12 px), and line icons for bookmarks, time, date, price, home and profile are drawn in the brand yellow.']))
    out.append(G(S('hatachana-wordmark', 'Hatachana wordmark and icon on black, with the tagline', 'Wordmark, icon and tagline'),
                 R([('hatachana-board-type', 'Hatachana typography scale and colour palette with hex values', 'Typography and colour'), ('hatachana-icons', 'Hatachana line icon set: bookmark, clock, calendar, home, price tag, profile', 'Icon set')])))
    out.append(T('People first, then components.',
        ['Character illustrations make the experience feel more human against the station’s heavier urban character. The same explorers appear in the identity and inside the app.',
         'Reusable buttons and form fields, together with the explorer characters, mean every screen draws on the same parts.']))
    out.append(G(R([('hatachana-01', 'Female urban explorer illustration', None), ('hatachana-02', 'Male urban explorer illustration', None)], maxh=420),
                 S('hatachana-board-comp', 'Hatachana buttons, form fields and character illustrations', 'Components and illustrations')))
    out.append(T('Discover. Choose. Book.', 'The core of the app is tour discovery and booking: a card list of tours, a detail page with duration, price, date, guide and group size, and a booking confirmation. Onboarding and account screens support it.'))
    out.append(G(R([('hatachana-s-list', 'Tour browsing screen with tour cards', 'Discover — tour list'), ('hatachana-s-details', 'Tour details screen', 'Choose — tour details'), ('hatachana-s-popup', 'Booking confirmation popup', 'Book — confirmation')], maxh=470, kind='rph scr'),
                 R([('hatachana-s-splash1', 'Onboarding screen with the explorer holding a camera', 'Onboarding'), ('hatachana-s-splash2', 'Onboarding screen with the walking traveller', 'Onboarding'), ('hatachana-s-signup', 'Sign-up form', 'Sign-up'), ('hatachana-s-login', 'Sign-in screen with wordmark', 'Sign-in')], maxh=420, kind='rph scr')))
    out.append(T('The identity in use.', 'The wordmark, illustration and palette carry from the app to a landing page, shown here on a laptop. Hatachana is an academic concept, not a client project.'))
    out.append(G(R([('hatachana-web', 'Hatachana landing page', 'Landing page'), ('hatachana-laptop', 'Hatachana landing page on a laptop', 'Landing page on a laptop')])))
    return out

def body_sambusak():
    out = []
    out.append(cover('#fff', '2.05', '<div class="sbhero">' + img('sambusak-02', 'Give Me Sambusak Hebrew wordmark', '(max-width:700px) 44vw, 520px', True) + img('home-07-cut', 'Give Me Sambusak paper bag, box, wrapping and cup packaging', '(max-width:700px) 50vw, 700px', True) + '</div>'))
    out.append(T('One dish. A whole brand.',
        ['The brief was to build a complete street-food brand around a single dish, from identity and packaging to a physical exhibition stand and a digital ordering experience. The challenge was to take sambusak, a familiar Middle Eastern pastry, and make it feel relevant, playful and desirable to a younger Tel Aviv audience.',
         'The concept puts a traditional food in a younger, more expressive visual language. Bold colour and playful graphics sit against deliberately rough cardboard, a contrast between the dish’s roots and a contemporary street-food feel. Customisation became part of the idea: the sambusak is something people build around their own taste.']))
    out.append(T('Built to be seen from a distance.', 'An energetic palette of yellow, blue and pink, bold graphic symbols and an informal typographic style. The Hebrew wordmark leads, and a small set of illustrated symbols extends the brand beyond the logo into packaging, signage and interfaces.'))
    out.append(G('<figure class="one" style="max-width:1200px">' + Z('sambusak-01', 'Give Me Sambusak typography, palette and food icon system', 'Graphic language — typography, palette and icons') + _cap('Graphic language — typography, palette and icons') + '</figure>'))
    out.append(T('Cardboard as part of the brand.', 'The same system runs across takeaway bags, food containers and supporting materials. Plain cardboard surfaces are left visible as part of the brand, not hidden.'))
    out.append(G(R([('sambusak-03', 'Branded kraft paper bag on a café table', 'Paper bag'), ('sambusak-04', 'Physical Give Me Sambusak packaging samples', 'Packaging samples')]),
                 S('sambusak-05', 'Yellow and blue branded takeaway cups', 'Takeaway cups')))
    out.append(T('A branded environment.', 'The stand is built from cardboard boxes, so the material itself becomes part of the identity. Graphics, packaging and physical form were designed together as one environment, not a neutral display.'))
    out.append(G(S('sambusak-10', 'The full Give Me Sambusak cardboard stand: stacked boxes, a table with packaging, a tablet display and hanging signs', 'Exhibition stand — full set-up')))
    out.append(G(R([('sambusak-06', 'Branded street-food stand front', 'Stand — front'), ('sambusak-07', 'Cardboard boxes with the Give Me Sambusak wordmark printed on paper labels', 'Wordmark labels'), ('sambusak-08', 'Street-food stand side with oversized graphics', 'Stand — side')])))
    out.append(G(S('sambusak-11', 'A blue hanging box and a cardboard sign with the Give Me Sambusak wordmark', 'Hanging signage')))
    out.append(T('Build your own sambusak.', 'A self-ordering tablet carries the same personality into a working ordering flow. Users can pick a ready-made option or build their own by choosing size, dough, filling, toppings and dips. The wordmark, palette and illustrated symbols stay fixed across packaging, stand and screens; what changes is the surface they sit on.'))
    out.append(G(R([('sambusak-ord-welcome', 'Self-ordering welcome screen with the wordmark and a start-order button', 'Welcome screen'), ('sambusak-ord-dough', 'Self-ordering screen for choosing the dough', 'Build step — dough')]),
                 R([('sambusak-ord-toppings', 'Self-ordering screen for choosing toppings', 'Build step — toppings'), ('sambusak-ord-dips', 'Self-ordering screen for choosing dips', 'Build step — dips')])))
    return out

def body_vinoguard():
    out = []
    out.append(cover('#D6D6D6', '1.75', '<div class="full">' + img('vinoguard-hero', 'VinoGuard smart stopper, companion app screens and an open wine booklet', '100vw', True) + '</div>', 'fullimg'))
    out.append(T('Good wine deserves more time.',
        ['The idea behind VinoGuard came from my personal interest in wine and a problem I had experienced myself: opening a bottle without necessarily wanting to finish it.',
         'Once opened, wine is exposed to oxygen, and unsuitable storage conditions can affect its quality. For people without extensive knowledge of wine, understanding how to preserve it properly can be complicated.',
         '<em class="hmw">How might we make wine preservation more accessible without requiring users to become wine experts?</em>']))
    out.append(T('Understanding wine beyond the bottle.',
        ['I began by researching wine culture, preservation methods, aging processes, storage conditions and connected technologies. The research also included a market survey and an exploration of existing wine preservation products, from traditional vacuum stoppers to more advanced preservation systems: Circle Joy (vacuum preservation and opening-date tracking), Coravin (inert gas preservation and pouring), UIXOO (vacuum preservation and temperature display) and Repour (oxygen absorption).',
         'The survey indicated interest in preserving wine after opening and in the proposed smart stopper concept. This is a snapshot of the original 2023 research, not an updated market analysis. The opportunity was to combine physical preservation with accessible information and personalized digital guidance.',
         'Two conceptual personas, developed during the academic project, represent different levels of experience and shared concerns.'],
        deflist([('Michal, 28', 'Software developer, the curious enthusiast. Enjoys discovering new wines but has limited knowledge of preservation and storage, and wants to enjoy different bottles without worrying about wasting them.'),
                 ('Adam, 40', 'Stock trader, the experienced collector. Has a valuable wine collection and a demanding lifestyle, and wants a convenient way to monitor storage conditions and reduce uncertainty around wine preservation.')])))
    out.append(T('Connecting tradition with technology.',
        ['VinoGuard was conceived as a smart wine stopper connected to a dedicated mobile application. The proposed device monitors temperature, humidity and light exposure, while an integrated inert gas mechanism is intended to help reduce oxidation.',
         'The companion app translates this information into accessible insights, notifications and personalized recommendations. This is a design concept; the technology was not built or tested.',
         'My initial visual exploration was inspired by wine itself. I experimented with real wine, brush strokes, glass imprints and organic stains to develop an expressive graphic language. As the project evolved, I realized that this direction communicated the traditional and artistic character of wine but did not sufficiently reflect the technological nature of the product. I moved toward a more restrained, minimal visual language that balanced wine culture with contemporary consumer technology.']))
    out.append(T('Preserving the essence.',
        ['The naming process explored several concepts related to wine, preservation and continuity (CorkSense, WineSavor, Winefinity, WineGuard). The final name, VinoGuard, combines the Italian word for wine, Vino, with the idea of protection.',
         'The logo exploration incorporates the infinity symbol as a visual expression of continuity and preservation, while referencing the form of the product. The identity combines restrained typography, wine-inspired burgundy, neutral tones and minimal line iconography.']))
    out.append(G(BD('<div class="wm">' + img('vinoguard-wordmark', 'VinoGuard wordmark with the tagline Fine Wine Any Time', '(max-width:700px) 80vw, 60vw') + '<img class="sym" src="assets/vinoguard-symbol.svg" width="87" height="44" alt="VinoGuard infinity symbol" loading="lazy" decoding="async"></div>', 'off'),
                 S('vinoguard-brand-sheet', 'VinoGuard typography in Noto Sans Hebrew, colour palette and line icon set', 'Typography (Noto Sans Hebrew), colour — burgundy #6C073C, off white #F6F6F8, neutral gray #666666 — and line icons')))
    out.append(T('Giving the concept a physical form.',
        ['The physical product development began with defining the proposed functionality of the smart stopper: a digital display, environmental monitoring, an inert gas cartridge and an integrated pouring mechanism.',
         'I translated these requirements into two-dimensional drawings and explored different forms through 3D modeling. The aim was a recognizable consumer product that felt contemporary while remaining appropriate for the world of wine. The object is a conceptual product, shown as renders only.']))
    out.append(G(S('vinoguard-display-closeup', 'Close-up render of the burgundy stopper with its display', 'Display close-up'),
                 BD(R([('vinoguard-product-drawing', 'Line drawing of the VinoGuard stopper with annotated parts in Hebrew', 'Early drawing'), ('vinoguard-render-black', 'VinoGuard stopper render in black', 'Black'), ('vinoguard-render-silver', 'VinoGuard stopper render in silver', 'Silver'), ('vinoguard-render-burgundy', 'VinoGuard stopper render in burgundy', 'Burgundy, the final colour'), ('vinoguard-product-bottle', 'VinoGuard burgundy stopper fitted on a dark wine bottle', 'Final visualization')], maxh=520, kind='rph'), 'stone')))
    out.append(T('Turning information into understanding.',
        ['The mobile application was designed as the digital counterpart to the physical product. I explored the information structure and how users would reach the relevant data, then developed the screens in Figma.',
         'The proposed experience brings together bottle management, wine information, environmental insights and personalized preservation guidance. It was not tested with users.']))
    out.append(G(BD(R([('vinoguard-flow', 'Flow chart linking the VinoGuard app screens', 'Screen flow'), ('vinoguard-app-list', 'App screen listing the wines in the collection with storage readings', 'Bottle management'), ('vinoguard-ui-detail', 'App screen with wine details, storage conditions and pairing suggestions', 'Bottle details and guidance', 0.4964)], maxh=700, kind='rph'), 'stone')))
    out.append(T('One identity across multiple touchpoints.',
        ['I experimented with studio lighting, reflections, fabrics and textured surfaces to create imagery for both the digital experience and the marketing materials. The aim was a calm, dark and quiet atmosphere in which the stopper reads as a natural part of the table.',
         'The identity was then extended across physical packaging, promotional materials, social media visuals and an educational booklet for people beginning to explore wine (shown in the opening image). The aim was one recognizable identity, adapted to each medium.']))
    out.append(G(S('vinoguard-scene-stopper', 'Wine bottle with the VinoGuard stopper, a glass and a cork on a dark table by a window', 'Product scene with the stopper in place'),
                 R([('vinoguard-poster-01', 'Poster with the line “There are things time does not affect”: burgundy stopper on a rosé bottle beside a clock', 'Poster: rosé'), ('vinoguard-poster-02', 'Poster with the same line on a dark wood background with a red wine bottle and a clock', 'Poster: red'), ('vinoguard-poster-03', 'Poster with the same line on a light background with a white wine bottle and a clock', 'Poster: white')], kind='rph'),
                 R([('vinoguard-packaging', 'White VinoGuard packaging box with a bottle outline and a burgundy lid', 'Packaging'), ('vinoguard-social-01', 'Instagram post mock-up: a white wine bottle on a table at home', 'Social post'), ('vinoguard-social-02', 'Instagram post mock-up: a red wine bottle and a glass beside a steak', 'Social post'), ('vinoguard-social-03', 'Instagram post mock-up: a white wine bottle in a kitchen', 'Social post')], maxh=640, kind='rph')))
    out.append(T('From idea to complete experience.',
        ['VinoGuard was an opportunity to take an idea from initial research to a complete brand and product experience.',
         'The project taught me the importance of experimentation, recognizing when a creative direction needs to change, and maintaining a coherent visual identity across physical and digital formats. It represents an important stage in my development as a designer and my interest in connecting visual communication with product experiences.']))
    return out


BODIES = dict(campaign=body_campaign, marketplace=body_marketplace, hatachana=body_hatachana, sambusak=body_sambusak, vinoguard=body_vinoguard)

def balance(parts):
    """Merge neighbouring text-only sections into one two-column block, so text never stacks."""
    import re
    out = []
    pat = re.compile(r'^<section class="sx text"><div class="sx-in">(<div class="sx-t">.*</div>)</div></section>$', re.S)
    k = 0
    while k < len(parts):
        m = pat.match(parts[k]) if k + 1 < len(parts) else None
        n = pat.match(parts[k + 1]) if m else None
        if m and n:
            out.append(f'<section class="sx text duo"><div class="sx-in">{m.group(1)}{n.group(1)}</div></section>')
            k += 2
        else:
            out.append(parts[k]); k += 1
    return out

def case_page(i):
    p = PROJECTS[i]
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    prv = PROJECTS[(i - 1) % len(PROJECTS)]
    meta = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['meta'])
    badge_cls = 'real' if p['kind'] == 'real' else 'acad'
    note_txt = '' if p['kind'] == 'real' else '<span class="acad-note">Academic concept — not a client project</span>'
    nbg, nimg, nalt = NEXT_THUMB[nxt['slug']]
    nxt_img = img(nimg, nalt, '(max-width:700px) 80vw, 380px')
    html = head(esc(SEO[p['slug']]['title']), esc(SEO[p['slug']]['desc']), 'inner case', og='og-' + p['slug'], page=p['slug'] + '.html', ogalt=esc(SEO[p['slug']]['alt']), ld=ld_project(p))
    html += header('section')
    html += f'''<main id="main">
<section class="ch wrap">
<div class="ch-top"><a class="back-link" href="index.html#work">← Selected work</a><span class="kind {badge_cls}">{p['kind_label']}</span></div>
<div class="ch-main"><h1 class="ct">{p['title']}</h1><div class="ci"><p class="cl">{p['lead']}</p>{note_txt}</div></div>
</section>
'''
    _b = BODIES[p['slug']]()
    html += _b[0] + f'<div class="cmx"><dl class="cm">{meta}</dl></div>' + '\n'.join(_b[1:])
    nfg = ''
    html += f'''
<section class="nxb{nfg}" style="--bg:{nbg}" aria-label="Next project"><div class="nxb-top wide"><span class="lab">Project {p['n']} of 0{len(PROJECTS)}</span><a class="prev-link" href="{prv['slug']}.html">← {prv['short']}</a></div>
<a class="nxb-a wide" href="{nxt['slug']}.html"><div class="nxb-t"><span class="lab">Next project</span><span class="nx-h">{nxt['short']}</span><span class="kind {'real' if nxt['kind']=='real' else 'acad'}">{nxt['kind_label']}</span></div><span class="nxb-m">{nxt_img}<span class="go" aria-hidden="true">↗</span></span></a></section>
</main>
'''
    html += FOOTER
    open(f"{ROOT}/{p['slug']}.html", 'w').write(html)


# ---------------------------------------------------------------- draft pages (not linked from the homepage)
ANALYTICS = '<script src="analytics.js" defer></script>'
NOINDEX = '<meta name="robots" content="noindex,nofollow">'

def draft_page(slug, title, short, lead, desc, meta, body):
    html = head(f'{short} — Tzadik Azaria', desc, 'inner case', NOINDEX)
    html += header('section')
    mt = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in meta)
    html += f"""<main id="main">
<section class="ch wrap">
<div class="ch-top"><a class="back-link" href="index.html#work">← Selected work</a><span class="kind acad">Academic concept</span></div>
<div class="ch-main"><h1 class="ct">{title}</h1><div class="ci"><p class="cl">{lead}</p><span class="acad-note">Academic concept — not a client project</span><span class="acad-note draft-note">Draft page — original images still needed</span></div></div>
<dl class="cm">{mt}</dl>
</section>
"""
    html += '\n'.join(body)
    html += '\n</main>\n' + FOOTER
    os.makedirs(DRAFTS, exist_ok=True)
    open(f'{DRAFTS}/{slug}.html', 'w').write(html)

def body_tree():
    out = []
    out.append(cover('#fff', '2.05', ph('Hero: two phones showing the Tree Tower build screen and tower view', '2.05')))
    out.append(sec('01', 'Challenge', 'Simple idea, clear interface.', 'Turn a simple stacking-game idea into an interface that feels playful and easy to understand, while still supporting building choices, resources, upgrades and progression.'))
    out.append(sec('02', 'Goal', 'The world stays the hero.', 'Create a cohesive experience where the fantasy world remains the focus, while controls, stats and actions stay clear enough for quick mobile interaction.'))
    out.append(sec('03', 'Core flow', 'Four repeatable actions.', 'The main flow is organised around four actions: view the tower, choose a structure, review its attributes, and build or upgrade it.',
        steps([('Home', 'View the tower.'), ('Build', 'Choose a house.'), ('Preview', 'Check its stats.'), ('Build', 'Place it and grow.')]), 'top'))
    out.append(sec('04', 'Visual direction', 'Wood, forest and warmth.', 'The interface borrows its look from the game world: wooden controls, deep teal forest backgrounds, warm orange roofs, cream information cards and simple icons. This helps interface elements feel part of the environment, not layered on top of it.',
        sw([('Forest Teal', '#173F3D'), ('Warm Wood', '#A94F22'), ('Cream', '#F4EFE4'), ('Moss', '#72865B')]), 'top'))
    out.append(sec('05', 'Final UI', 'One system across the game.', 'The same buttons, resource counters and cards run through every screen, so navigation and information stay consistent.',
        '<div class="gal n4 phone-ph">' + ph('Title screen with Play button', '0.5') + ph('Build menu: house cards with costs', '0.5') + ph('Tower view with resource counters', '0.5') + ph('Preview card with stats and Build button', '0.5') + '</div>', 'top'))
    out.append(sec('06', 'Outcome', 'A clearer game concept.', 'The final direction turns Tree Tower into a more complete mobile-game concept, connecting the playful visual world with a clear interface for building, upgrading and tracking progress. Designing the system across several screens made it easier to keep navigation, buttons, resources and information consistent.'))
    out.append('<section class="sx text"><div class="sx-in"><div class="sx-t"><p class="lab">More</p><p><a class="text-link" href="index.html#work">Back to selected work <span aria-hidden="true">→</span></a></p></div></div></section>')
    return out

def body_cupid():
    out = []
    out.append(cover('#fff', '2.05', ph('Hero: phone mockup showing the home screen with date ideas', '2.05')))
    out.append(sec('01', 'Challenge', 'Planning a date is hard work.', 'Planning a perfect date is stressful and time-consuming. People often struggle to find activities both partners will enjoy. Cupid’s Helper offers a curated selection of date ideas shaped by the user’s preferences, so romantic planning feels simple and enjoyable.'))
    out.append(sec('02', 'Planning journey', 'One date, four steps.', 'In the scenario, Ronan wants a romantic date and opens the app to plan it. He signs in, searches, and gets several ideas from the app’s database: movies, restaurants, concerts and art galleries. He reads the details of each option, picks one, and shares it with Rona so they can coordinate and meet on time.',
        steps([('Sign in', 'Open the app and log in.'), ('Browse', 'Movies, restaurants, concerts and galleries.'), ('Compare', 'Read each option’s details.'), ('Share', 'Send the chosen date to a partner.')]), 'top'))
    out.append(sec('03', 'Key screens', 'Built around browsing.', 'The home screen puts category icons at the top and recommended venues below as image cards. A venue screen shows a large photo, rating and details. The interface is in Hebrew, set right to left.',
        '<div class="gal n3 phone-ph">' + ph('Home: category icons and recommendations', '0.5') + ph('Venue detail screen', '0.5') + ph('Share-with-partner screen', '0.5') + '</div>', 'top'))
    out.append(sec('04', 'Visual identity', 'Soft pinks and purples.', 'The visual design aims for an inviting, romantic look: a palette of soft pinks and purples, with considered typography and icons, to make the stressful job of planning a date feel easy and pleasant.',
        sw([('Blush Pink', '#F9EAF4'), ('Deep Orchid', '#9B4F8B'), ('Violet', '#683D9E'), ('Night', '#1A1A2E')]), 'top'))
    out.append(sec('05', 'Supporting screens', 'Beyond the main flow.', 'A splash screen with the logo, and two dark, social-style screens.',
        '<div class="gal n3 phone-ph">' + ph('Splash screen with logo', '0.5') + ph('Instagram-style promo screens', '0.5', 2) + '</div>', 'top'))
    out.append('<section class="sx text"><div class="sx-in"><div class="sx-t"><p class="lab">More</p><p><a class="text-link" href="index.html#work">Back to selected work <span aria-hidden="true">→</span></a></p></div></div></section>')
    return out

# ---------------------------------------------------------------- home
STAGE = ('''<div class="stage"><span class="disc" aria-hidden="true"></span><span class="gshadow" aria-hidden="true"></span>'''
         '''<img class="me" src="assets/me-standing.webp" width="508" height="1421" alt="Illustrated portrait of the designer" fetchpriority="high" decoding="async">'''
         '''<span class="chip c1" aria-hidden="true">Brand</span><span class="chip c2" aria-hidden="true">Digital</span><span class="chip c3" aria-hidden="true">UI</span>'''
         '''<a class="badge" href="#contact" aria-label="Open to full-time roles. Get in touch"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="bp" d="M60 60m-45 0a45 45 0 1 1 90 0a45 45 0 1 1-90 0"/></defs><text><textPath href="#bp" textLength="278" lengthAdjust="spacing">OPEN TO FULL-TIME ROLES · BRAND · DIGITAL · UI · </textPath></text></svg><i aria-hidden="true">↗</i></a></div>''')

def home():
    feat = BY['campaign']
    def tile_media(slug):
        if slug == 'campaign':
            return ('<span class="pj-m quad" style="--bg:#1D1D1F"><span class="quad-in">'
                    + img('campaign-22', 'Fine Rituals Tax Free campaign', '(max-width:700px) 45vw, 20vw', True)
                    + img('campaign-11', 'Repair sunscreen product visual', '(max-width:700px) 45vw, 20vw', True)
                    + img('campaign-20', 'Pickle candle campaign', '(max-width:700px) 45vw, 20vw', True)
                    + img('campaign-24', 'Mega Mystery Box campaign', '(max-width:700px) 45vw, 20vw', True)
                    + '</span><span class="go" aria-hidden="true">↗</span></span>')
        if slug == 'marketplace':
            return ('<span class="pj-m" style="--bg:#E8E5DF"><span class="mk">'
                    + img('marketplace-09', 'Beauty product listing with benefit icons', '(max-width:700px) 60vw, 24vw')
                    + img('marketplace-02', 'Lip product benefits and features', '(max-width:700px) 60vw, 24vw')
                    + '</span><span class="go" aria-hidden="true">↗</span></span>')
        if slug == 'hatachana':
            return ('<span class="pj-m" style="--bg:#1E1E1E"><span class="ht">'
                    + img('hatachana-01', 'Illustrated urban explorer', '(max-width:700px) 40vw, 14vw')
                    + img('home-05', 'Hatachana mobile tour experience', '(max-width:700px) 40vw, 16vw')
                    + '</span><span class="go" aria-hidden="true">↗</span></span>')
        if slug == 'vinoguard':
            return ('<span class="pj-m vgh" style="--bg:#D6D6D6">'
                    + img('vinoguard-hero', 'VinoGuard stopper, open wine booklet and app screens', '(max-width:700px) 92vw, 80vw')
                    + '<span class="go" aria-hidden="true">↗</span></span>')
        return ('<span class="pj-m sbp" style="--bg:#F0F0EE">'
                + img('sambusak-cover', 'Cardboard stand, packaging and signage for Give Me Sambusak', '(max-width:700px) 92vw, 30vw', False, 'phot')
                + '<span class="go" aria-hidden="true">↗</span></span>')
    LINES = {
        'campaign': 'Hebrew campaign creative for an online beauty store: social posts, ads, emails and banners.',
        'marketplace': 'Product benefits turned into clear, consistent listing images that read at thumbnail size.',
        'hatachana': 'A bus station reimagined as a place to explore: identity, illustrated explorers and a tour app.',
        'sambusak': 'One playful street-food character, from paper bag to self-ordering screen.',
        'vinoguard': 'A smart wine stopper with its own identity, app and packaging, designed end to end.',
    }
    KICK = {'campaign': 'Commercial · Fine Rituals', 'marketplace': 'Commercial · E-commerce', 'hatachana': 'Academic · Brand + app',
            'sambusak': 'Academic · Brand', 'vinoguard': 'Academic · Brand + product'}
    def tile(p, featured=False):
        cls = 'pj feat' if featured else 'pj'
        k = 'real' if p['kind'] == 'real' else 'acad'
        extra = '<span class="pj-star">Featured</span>' if p['slug'] == 'campaign' else ''
        return (f'<a class="{cls} rv" href="{p["slug"]}.html">{tile_media(p["slug"])}'
                f'<span class="pj-c"><span class="pj-t"><span class="pj-cat"><i aria-hidden="true">{p["n"]}</i>{KICK[p["slug"]]}</span><h3>{p["short"]}</h3><span class="pj-line">{LINES[p["slug"]]}</span><span class="pj-tags">{"".join("<b>"+t.strip()+"</b>" for t in p["tag"].split("·")[:3])}</span></span>'
                f'<span class="pj-arrow" aria-hidden="true">↗</span><span class="pj-view" aria-hidden="true">View project ↗</span></span></a>')
    h = head(esc(SEO['home']['title']), esc(SEO['home']['desc']), 'home', og='og-home', home=True, ogalt=esc(SEO['home']['alt']), ld=ld_home())
    h += header('work')
    h += f'''<main id="main">
<section class="hero2" id="hero" aria-labelledby="hero-title">
<div class="hero2-in wide">
<h1 id="hero-title"><span>Design with clarity.</span><span class="l2">And a <b class="sel">point of view.<i class="hd tl"></i><i class="hd tr"></i><i class="hd bl"></i><i class="hd br"></i><em class="dim" aria-hidden="true">W 0 × H 0</em></b></span></h1>
<svg class="vec" role="group" aria-label="Interactive curve that reshapes the headline type"><path class="vp" d=""/><path class="vh" d=""/><g class="vpts"></g></svg>
<div class="hero-row"><p class="sub">Brand, digital and UI designer. I create visual identities, digital campaigns and interfaces, from first idea to final delivery.</p>
<div class="actions"><a class="cta" href="#work">Selected work <span aria-hidden="true">↓</span></a><a class="ghost" href="about.html">About me <span aria-hidden="true">→</span></a></div></div>
<div class="hero-foot">{STAGE}<span>Tzadik Azaria</span><p class="hint">Drag the yellow point to reshape the type.</p><span>Open to full-time roles</span></div></div></section>

<section class="work wrap" id="work" aria-labelledby="work-title"><div class="work-head"><h2 class="lede" id="work-title">Selected work</h2></div>
<div class="pj-grid">
{tile(PROJECTS[0], True)}
{tile(PROJECTS[1])}
{tile(PROJECTS[2])}
{tile(PROJECTS[3])}
{tile(PROJECTS[4], True)}
</div></section>

</main>
'''
    h += FOOTER
    open(f'{ROOT}/index.html', 'w').write(h)
    # legacy URL: home.html forwards to the canonical home page (written below with the other redirect stubs)

# ---------------------------------------------------------------- about
def about():
    h = head(esc(SEO['about']['title']), esc(SEO['about']['desc']), 'inner about', og='og-home', page='about.html', ogalt=esc(SEO['about']['alt']), ld=ld_about(), ptype='profile')
    h += header('about')
    exp = [
        ('OG Global Import', 'Digital Designer', 'Jul 2025 – May 2026', 'Designed digital and print assets for international beauty and wellness brands across e-commerce, social media, campaigns and retail. Created product visuals, banners, newsletters, marketplace content and promotional materials, working with marketing, sales, operations and external suppliers. Campaign, social, newsletter and website visuals for the company’s Israeli online store, Fine Rituals, and product visuals for its international e-commerce operations across Asian markets.'),
        ('Freelance', 'Graphic Designer', '2023 – 2025', 'Designed branding, brochures, signage, presentations and digital marketing materials for clients across different industries. Developed visual solutions around each client’s needs and managed projects from the initial brief through feedback, revisions and final delivery.'),
        ('ORT Hermelin College', 'Graphic Designer', 'Oct 2021 – Jul 2023', 'Designed posters, educational publications and marketing materials for college initiatives. Created digital and print assets and assisted students with design principles and creative software.'),
    ]
    xp = ''.join(f'<article class="xp"><span class="xn">0{i+1}</span><div class="xh"><h2>{o}</h2><p class="xm">{r} · {dt}</p></div><p>{d}</p></article>' for i, (o, r, dt, d) in enumerate(exp))
    h += f'''<main id="main"><div class="about-page wrap">
<section class="about-hero"><div><p class="eyebrow">About Tzadik</p><h1>Thoughtful design.<br><em>From idea<br>to execution.</em></h1></div><p class="about-intro">I’m Tzadik Azaria (<span lang="he" dir="rtl">צדיק עזריה</span>), a brand, digital and UI designer based in Israel, with in-house and freelance experience. I create e-commerce content, digital campaigns, social media assets, web visuals and print materials, with an eye for typography, layout and brand consistency.</p></section>
<section class="about-story"><p class="eyebrow">Background</p><div><p>I’ve worked in-house on e-commerce and campaign content for beauty and wellness brands, and as a freelancer on branding, signage, brochures and presentations for clients in different industries. I’m used to taking a project from brief and concept through to final production, and I enjoy adapting one visual idea to different channels and markets while keeping it consistent.</p><p>I hold a practical engineer diploma in media design from ORT Hermelin College. I’m now looking for a full-time role in a design studio, agency or in-house creative team.</p><div class="about-actions"><a class="text-link" href="assets/TzadikAzaria_CV.pdf" download="Tzadik-Azaria-CV.pdf">Download CV <span aria-hidden="true">↓</span></a><a class="text-link ghost-l" href="mailto:tzadikazaria@gmail.com">Get in touch <span aria-hidden="true">→</span></a></div></div></section>
<section class="experience-section"><p class="eyebrow">Experience</p><div class="experience-list">{xp}</div></section>
<section class="about-lists"><div><h2>Skills</h2><ul><li>Brand identity</li><li>Campaigns &amp; social visuals</li><li>E-commerce, product visuals &amp; marketplaces</li><li>Shopify &amp; email</li><li>Web design, landing pages &amp; responsive layouts</li><li>Print, packaging &amp; production</li><li>Presentations &amp; video editing</li></ul></div><div><h2>Tools</h2><ul><li>Figma · Wix Studio</li><li>Adobe Photoshop · Illustrator</li><li>Adobe InDesign · Premiere Pro</li><li>Shopify · Blender</li></ul></div><div><h2>Education</h2><p>ORT Hermelin College<br>Practical Engineer Diploma<br>in Media Design</p><p class="education-note">Graduated with Distinction</p><h2 class="lang-h">Languages</h2><p>Hebrew — native<br>English — professional</p></div></section></div></main>
'''
    h += FOOTER
    open(f'{ROOT}/about.html', 'w').write(h)

home(); about()
for i in range(len(PROJECTS)):
    case_page(i)
draft_page('tree-tower', 'Tree Tower', 'Tree Tower', 'A cozy mobile building game concept where players grow a vertical village by stacking and upgrading tree houses.',
           'Academic concept: UI and visual direction for Tree Tower, a mobile tree-house building game.',
           [('Project', 'Academic concept'), ('Platform', 'Figma'), ('Scope', 'App design'), ('Year', '2023')], body_tree())
draft_page('cupids-helper', 'Cupid’s Helper', 'Cupid’s Helper', 'An app concept for planning a date: curated venue ideas, sharing the plan with a partner, and a soft romantic look.',
           'Academic concept: a date-planning app with curated ideas, partner coordination and a romantic visual identity.',
           [('Project', 'Academic concept'), ('Platform', 'Figma'), ('Scope', 'App design'), ('Year', '2023')], body_cupid())
PUBLIC = ['', 'about.html', 'campaign.html', 'marketplace.html', 'hatachana.html', 'sambusak.html', 'vinoguard.html']
open(f'{ROOT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE_URL}{u}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n' for u in PUBLIC) + '</urlset>\n')
open(f'{ROOT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /assets/cv/\n\nSitemap: {SITE_URL}sitemap.xml\n')
open(f'{ROOT}/CNAME', 'w').write(SITE_URL.split('//')[1].strip('/') + '\n')

# redirect stubs: GitHub Pages has no server-side 301, so an instant meta refresh plus a canonical link is the closest equivalent
def stub(dest):
    d = esc(dest)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tzadik Azaria</title>'
            f'<link rel="canonical" href="{d}"><meta http-equiv="refresh" content="0; url={d}"></head><body><p>This page has moved. <a href="{d}">Continue to tzadikazaria.com</a>.</p></body></html>')
open(f'{ROOT}/home.html', 'w').write(stub(SITE_URL))
for old, dest in LEGACY.items():
    os.makedirs(f'{ROOT}/{old}', exist_ok=True)
    open(f'{ROOT}/{old}/index.html', 'w').write(stub(dest))

# 404 page: served by GitHub Pages for any unknown address; <base href="/"> keeps every relative link working from any depth
nf = head('Page not found | Tzadik Azaria', 'This page does not exist. Go to the portfolio of Tzadik Azaria.', 'inner case', NOINDEX).replace('<head><meta charset="utf-8">', '<head><meta charset="utf-8"><base href="/">', 1)
nf += header('none')
nf += '<main id="main"><section class="ch wrap"><p class="eyebrow">Error 404</p><h1 class="ct">Page not<br><em>found.</em></h1><p class="cl">That address does not exist on this site. It may be an old link from my previous portfolio.</p><p class="cl"><a class="text-link" href="index.html">Home</a> <a class="text-link" href="index.html#work">Selected work</a> <a class="text-link" href="about.html">About</a></p></section></main>\n' + FOOTER
open(f'{ROOT}/404.html', 'w').write(nf)
print('built')
