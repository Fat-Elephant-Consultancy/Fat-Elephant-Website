"""Builds the Fat Lab page (lab.html).

Run from the project folder:   python scripts/build_lab_page.py

Like the service pages, it takes the site's header and footer from about.html, so if the navigation
changes, update it there and run this again. This folder is not published (see .vercelignore).
"""
import html as htmllib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = 'https://fatelephant.co.in'

TITLE = 'Fat Lab | Products We Build In-House'
DESC = 'Products Fat Elephant builds in-house: GoGo for kirana retail, Maxx for healthcare, Zha for learning Tamil and Zotto for mobile entertainment.'
assert len(TITLE) <= 60 and len(DESC) <= 155, (len(TITLE), len(DESC))

INTRO = ("Client work keeps us sharp. Our own products keep us honest. At Fat Lab we build software for problems we see "
         "up close: in neighbourhood shops, in clinics and classrooms, on the phones in our pockets. Everything here is "
         "designed, engineered and shipped in-house.")

# Each product: name, status, one-liner, description, tags, three facts, call to action, colours, logo size.
# colour = the card; text = the headline colour. (The stage tint for each product lives in css/lab.css.)
PRODUCTS = [
    {
        'id': 'gogo', 'name': 'GoGo',
        'status': 'In development · MVP', 'soon': False,
        'line': 'Retail intelligence for the neighbourhood kirana.',
        'desc': ("GoGo replaces the calculator and the notebook on the kirana counter. Retailers bill faster, scan supplier invoices "
                 "to update stock, and close each day with a one-tap summary of sales, cash vs UPI, and top products. Behind the "
                 "scenes, every day of trading builds something most shopkeepers have never had: a verifiable record of their business."),
        'tags': ['Android-first', 'Tamil + English', 'OCR', 'Offline-first', 'AI'],
        'facts': [('Category', 'Retail'), ('Stage', 'MVP in development'), ('Platform', 'Android-first')],
        'cta': ('wait', 'Get early access'),
        'colour': '#06127a', 'text': '#06127a', 'lh': 50,
        'logo': ('gogo.png', 440, 123),
    },
    {
        'id': 'maxx', 'name': 'Maxx',
        'status': 'In development · Pilot in Chennai', 'soon': False,
        'line': 'Healthcare, finally comparable.',
        'desc': ("Finding a doctor, a lab test or a pharmacy shouldn't mean five phone calls and guesswork about the bill. Maxx brings "
                 "local clinics, diagnostic centres and pharmacies into one place. You can compare prices, see what your insurance "
                 "actually covers (government schemes included), and read real patient feedback, so you know where to go and what "
                 "you'll pay before you leave home."),
        'tags': ['Health aggregator', 'Price comparison', 'Insurance check', 'Tamil + English'],
        'facts': [('Category', 'Healthcare'), ('Stage', 'Pilot in Chennai'), ('Languages', 'Tamil + English')],
        'cta': ('wait', 'Join the waitlist'),
        'colour': '#0a0b2a', 'text': '#0a0b2a', 'lh': 56,
        'logo': ('maxx.png', 440, 148),
    },
    {
        'id': 'zha', 'name': 'Zha',
        'status': 'In development', 'soon': False,
        'line': 'Learn Tamil through its stories.',
        'desc': ("Zha is an interactive app for learning the Tamil language and its history through play. Learners move through "
                 "illustrated worlds, from a tea-shop neighbourhood to the streets of Chennai, guided by characters, collecting "
                 "stories and artefacts as they go. It's built for the diaspora child, the curious adult and everyone in between."),
        'tags': ['Gamified learning', 'Interactive storytelling', 'Mobile', 'Education'],
        'facts': [('Category', 'Education'), ('Stage', 'In development'), ('Platform', 'Mobile')],
        'cta': ('wait', 'Join the waitlist'),
        'colour': '#0b5bd9', 'text': '#0a56c0', 'lh': 92,
        'logo': ('zha.png', 440, 428),
    },
    {
        'id': 'zotto', 'name': 'Zotto',
        'status': 'Coming soon', 'soon': True,
        'line': 'One network. Infinite entertainment.',
        'desc': ("The smartphone is the world's main screen, but it has never had a network of its own. Zotto is building one: "
                 "drama, comedy, music, live events and creator-led shows made for mobile, with Smart Breaks, optional pauses "
                 "that offer discovery instead of interruption."),
        'tags': ['Mobile entertainment', 'Creator ecosystem', 'AI personalisation', 'Streaming'],
        'facts': [('Category', 'Entertainment'), ('Stage', 'Coming soon'), ('Platform', 'Mobile')],
        'cta': ('link', 'Visit Zotto', 'https://zotto-three.vercel.app/'),
        'colour': '#cf3109', 'text': '#cf3109', 'lh': 88,
        'logo': ('zotto.png', 422, 440),
    },
]


def esc(s):
    return htmllib.escape(s, quote=False)


def attr(s):
    return htmllib.escape(s, quote=True)


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8', newline='') as f:
        return f.read().replace('\r\n', '\n')


# ---------------------------------------------------------------- shared chrome
about = read('about.html')
HEADER = re.search(r'<header class="navbar">.*?</header>', about, re.S).group(0).replace(' class="active"', '')
assert '<li><a href="/lab">Fat Lab</a></li>' in HEADER, 'the menu in about.html needs a Fat Lab link first'
HEADER = HEADER.replace('<li><a href="/lab">Fat Lab</a></li>', '<li><a href="/lab" class="active">Fat Lab</a></li>', 1)
FOOTER = re.search(r'<footer class="site-footer">.*?</footer>', about, re.S).group(0)

URL = ORIGIN + '/lab'

jsonld = json.dumps({
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'CollectionPage',
            '@id': URL + '#page',
            'name': 'Fat Lab',
            'description': DESC,
            'url': URL,
            'isPartOf': {'@id': ORIGIN + '/#website'},
            'about': {'@id': ORIGIN + '/#organization'},
            'hasPart': [{'@type': 'CreativeWork', 'name': p['name'], 'description': p['line']} for p in PRODUCTS],
        },
        {
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': ORIGIN + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Fat Lab'},
            ],
        },
    ],
}, indent=2, ensure_ascii=False)

HEAD = '''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fat Elephant">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{origin}/og/lab.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Fat Lab: GoGo, Maxx, Zha and Zotto, products built in-house by Fat Elephant">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fffdee">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">
{jsonld}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700;800&family=Manrope:wght@400;500;600;700;800&family=Caveat:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="/css/lab.css">
</head>
<body class="page-lab">

'''

TAIL = '''

<dialog class="lab-dialog" id="labDialog" aria-labelledby="labDialogTitle">
  <form class="lab-form" id="labForm" novalidate>
    <button type="button" class="lab-close" data-close aria-label="Close">&times;</button>
    <p class="lab-dialog-eyebrow" id="labDialogEyebrow">Fat Lab</p>
    <h2 id="labDialogTitle">Join the waitlist</h2>
    <p class="lab-dialog-text" id="labDialogText">Leave your email and we will write when it is ready. We will only use it for that.</p>
    <label class="sr-only" for="labEmail">Your email</label>
    <input type="email" id="labEmail" placeholder="you@company.com" autocomplete="email" required>
    <input type="text" name="website" class="ship-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="lab-error" id="labError" role="alert"></p>
    <button type="submit" class="btn btn-primary" id="labSubmit">Notify me</button>
    <p class="lab-fine">See our <a href="/privacy">Privacy Policy</a>.</p>
  </form>
  <div class="ship-done lab-done" id="labDone" hidden>
    <div class="ship-check">
      <svg viewBox="0 0 80 80" aria-hidden="true" focusable="false"><circle class="ship-ring" cx="40" cy="40" r="30"/><path class="ship-tick" d="M27 41l9 9 18-20"/></svg>
    </div>
    <p class="ship-heading">You are on the list.</p>
    <p id="labDoneText" role="status"></p>
    <button type="button" class="btn btn-outline" data-close>Close</button>
  </div>
</dialog>

<script src="/js/analytics.js"></script>
<script src="/js/main.js"></script>
<script src="/js/lab.js"></script>
</body>
</html>
'''

CHEVRON_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M15 5l-7 7 7 7"/></svg>'
CHEVRON_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M9 5l7 7-7 7"/></svg>'


def card(p, i):
    f, w, h = p['logo']
    rows = '\n'.join('          <div><dt>%s</dt><dd>%s</dd></div>' % (esc(k), esc(v)) for k, v in p['facts'])
    if p['cta'][0] == 'link':
        cta = '<a class="lab-cta" href="%s" target="_blank" rel="noopener" data-visit="%s">%s <span aria-hidden="true">&rarr;</span></a>' % (
            attr(p['cta'][2]), p['id'], esc(p['cta'][1]))
    else:
        cta = '<button type="button" class="lab-cta" data-waitlist="%s" data-name="%s">%s <span aria-hidden="true">&rarr;</span></button>' % (
            p['id'], attr(p['name']), esc(p['cta'][1]))
    return '''      <article class="lab-card%s" data-product="%s" style="--card: %s; --lh: %dpx">
        <button type="button" class="lab-pick" aria-label="Show %s"></button>
        <div class="lab-plate"><img src="/assets/labs/%s" alt="%s logo" width="%d" height="%d" decoding="async"></div>
        <button type="button" class="lab-arrow lab-arrow--prev" aria-label="Previous product">%s</button>
        <button type="button" class="lab-arrow lab-arrow--next" aria-label="Next product">%s</button>
        <h2 class="lab-name">%s</h2>
        <p class="lab-status%s">%s</p>
        <p class="lab-line">%s</p>
        <dl class="lab-rows">
%s
        </dl>
        %s
      </article>''' % (' is-active' if i == 0 else '', p['id'], p['colour'], p['lh'], attr(p['name']), f, attr(p['name']), w, h,
                       CHEVRON_L, CHEVRON_R, esc(p['name']), ' is-soon' if p['soon'] else '', esc(p['status']), esc(p['line']), rows, cta)


def copy(p, i):
    tags = '\n'.join('          <li>%s</li>' % esc(t) for t in p['tags'])
    return '''      <div class="lab-copy%s" data-for="%s">
        <p class="lab-headline">%s</p>
        <p class="lab-desc">%s</p>
        <ul class="lab-tags">
%s
        </ul>
      </div>''' % (' is-active' if i == 0 else '', p['id'], esc(p['line']), esc(p['desc']), tags)


def body():
    cards = '\n'.join(card(p, i) for i, p in enumerate(PRODUCTS))
    copies = '\n'.join(copy(p, i) for i, p in enumerate(PRODUCTS))
    return '''<div class="page-header lab-header">
  <div class="container">
    <span class="eyebrow">In-house products</span>
    <h1>Fat Lab</h1>
    <p class="lab-sub">Products we&rsquo;re building for ourselves.</p>
    <p class="lab-intro">%s</p>
  </div>
</div>

<section class="lab" aria-label="Fat Lab products">
  <div class="container container--lab">
    <div class="lab-stage" id="lab" data-active="%s" data-i="0" data-side="right">
      <div class="lab-bar" aria-hidden="true"><span class="lab-brand">Fat Lab</span><span class="lab-count"><b id="labNum">1</b> / %d</span></div>

      <div class="lab-copies" aria-live="polite">
%s
      </div>

      <div class="lab-cards">
%s
      </div>
    </div>
  </div>
</section>
''' % (esc(INTRO), PRODUCTS[0]['id'], len(PRODUCTS), copies, cards)


page = HEAD.format(title=attr(TITLE), desc=attr(DESC), url=URL, origin=ORIGIN, jsonld=jsonld) + HEADER + '\n\n' + body() + '\n' + FOOTER + TAIL
assert '—' not in page, 'em dash found'

with open(os.path.join(ROOT, 'lab.html'), 'w', encoding='utf-8', newline='') as fh:
    fh.write(page)
print('wrote lab.html  (%d bytes)  title %d chars, description %d chars' % (len(page), len(TITLE), len(DESC)))
