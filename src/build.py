"""Builds the Sripath Foods website.
   python src/build.py  ->  website-preview/ (double-click index.html)  and  website-upload/ (put on the server)"""
import os, re, json, math, random, shutil, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from urllib.parse import quote
from data import *
SRC = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(SRC)
E = lambda s: html.escape(str(s), quote=True)
META = json.load(open(f'{SRC}/legacy/meta.json', encoding='utf8'))
MODE = 'preview'; CUR = ''

def u(path):
    """internal link: relative .html files for preview, clean addresses for upload"""
    p, _, h = path.partition('#'); h = '#' + h if h else ''
    if MODE == 'upload': return '/' + p + h
    f = p if '.' in p.split('/')[-1] else (p + 'index.html' if p == '' or p.endswith('/') else p + '.html')
    if f == CUR and h: return h
    return '../' * CUR.count('/') + f + h
def img(n): return u(f'assets/img/{n}')
def links(t): return re.sub(r'\{\{u:([^}]*)\}\}', lambda m: u(m.group(1)), t)
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def nice(d): x = datetime.date.fromisoformat(d); return f'{x.day} {x:%B %Y}'

# ------------------------------------------------------------ small parts
HEART = '<svg class="heart" viewBox="0 0 32 30" aria-hidden="true"><use class="liq" href="#wave"/><path class="line" d="M16 27.5C7 20.6 2.5 16 2.5 10.4 2.5 6.200 5.700 3 9.700 3c2.500 0 4.800 1.300 6.300 3.400C17.500 4.300 19.800 3 22.300 3c4 0 7.200 3.200 7.200 7.400 0 5.600-4.500 10.200-13.500 17.100Z"/></svg>'
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<clipPath id="hc"><path d="M16 27.5C7 20.6 2.5 16 2.5 10.4 2.5 6.200 5.700 3 9.700 3c2.500 0 4.800 1.300 6.300 3.400C17.500 4.300 19.800 3 22.300 3c4 0 7.200 3.200 7.200 7.400 0 5.600-4.500 10.200-13.500 17.100Z"/></clipPath>
</defs></svg>'''
HEART = HEART.replace('<use class="liq" href="#wave"/>', '<g clip-path="url(#hc)"><path class="liq" d="M-32 6q8-5 16 0t16 0 16 0 16 0 16 0 16 0V44H-32Z"/></g>')
def save_btn(name, extra=''):
    return f'<button class="save {extra}" type="button" aria-pressed="false" data-save="{E(name)}" aria-label="Add {E(name)} to sample box">{HEART}</button>'
SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="m15.500 15.500 5.500 5.500"/></svg>'

def nav():
    menu = ''.join(f'<a href="{u("products/"+c["slug"])}"><img src="{img(c["slug"]+".webp")}" alt="" width="52" height="52" loading="lazy"><span><b>{c["short"]}</b>{E(c["line"].split(".")[1].strip())}</span></a>' for c in CASINGS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top" id="top"><div class="bar">
<a class="brand" href="{u('')}" aria-label="Sripath Foods, home"><img src="{img('logo-mark.png')}" alt="" width="30" height="43"><span>Sripath<br>Foods</span></a>
<nav class="nav" id="nav" aria-label="Main">
<div class="has-menu"><button type="button" class="nav-a" aria-expanded="false" aria-controls="m-cas" data-menu>Casings<svg viewBox="0 0 12 8" aria-hidden="true"><path d="m1 1.500 5 5 5-5"/></svg></button>
<div class="menu" id="m-cas" hidden>{menu}<a class="menu-all" href="{u('products/viskoteepak-casing')}">Compare all four casings</a></div></div>
<a class="nav-a" href="{u('products/chemital-formulations')}">Formulations</a><a class="nav-a" href="{u('products/')}">Ingredients</a><a class="nav-a" href="{u('blog/')}">Blog</a><a class="nav-a" href="{u('#contact')}">Contact</a></nav>
<div class="tools"><form class="search" role="search" data-search><button type="button" class="ico" aria-label="Search products and articles" aria-expanded="false">{SEARCH}</button><input type="search" aria-label="Search products and articles" placeholder="Try garlic or salami" autocomplete="off" tabindex="-1"><div class="hits" hidden></div></form>
<a class="box" href="{u('#samples')}" aria-label="Sample box"><span class="boxicon">{HEART}</span><b data-count>0</b></a>
<button type="button" class="ico burger" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i><i></i></button></div>
</div></header>'''

def footer():
    return f'''<footer class="foot"><div class="wrap foot-g">
<div><img src="{img('logo-mark.png')}" alt="" width="46" height="66" loading="lazy"><p class="foot-line">Casings, formulations and ingredients for food manufacturers across India.</p></div>
<div><h2>Products</h2><ul>{''.join(f'<li><a href="{u("products/"+c["slug"])}">{c["name"]}</a></li>' for c in CASINGS)}<li><a href="{u('products/chemital-formulations')}">Chemital formulations</a></li>{''.join(f'<li><a href="{u("products/#"+k)}">{t}</a></li>' for k,s,t,d,i in INGREDIENTS)}</ul></div>
<div><h2>Company</h2><ul><li><a href="{u('blog/')}">Blog</a></li><li><a href="{u('#ordering')}">How ordering works</a></li><li><a href="{u('#contact')}">Contact</a></li><li><a href="{u('privacy-policy')}">Privacy policy</a></li><li><a href="{u('terms-and-conditions')}">Terms and conditions</a></li></ul></div>
<div><h2>Reach us</h2><address>{'<br>'.join(ADDRESS)}</address><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a>{wa_line()}</p><p class="soc">{' '.join(f'<a href="{h}" rel="noopener">{n}</a>' for n,h in SOCIAL)}</p></div>
</div><p class="wrap legal">© {datetime.date.today().year} Sripath Foods. ViskoTeepak, Wienie-Pak and Nova are trademarks of ViskoTeepak. Chemital product names belong to Chemital.</p></footer>'''

ORG = {'@type': ['Organization', 'LocalBusiness'], '@id': SITE + '/#organization', 'name': 'Sripath Foods', 'url': SITE + '/', 'logo': SITE + '/assets/img/apple-touch-icon.png', 'image': SITE + '/assets/img/og.jpg',
       'description': 'Exclusive ViskoTeepak sausage casing importer in India, and supplier of food formulations, dehydrated vegetables, herbs, spices and spray dried fruit powders.', 'email': EMAIL, 'telephone': '+91-99944-02911',
       'address': {'@type': 'PostalAddress', 'streetAddress': '2nd Floor, CCAT Building, Site No. 34, 3rd Street Hindustan Avenue, Nava India', 'addressLocality': 'Coimbatore', 'addressRegion': 'Tamil Nadu', 'postalCode': '641028', 'addressCountry': 'IN'},
       'areaServed': 'IN', 'sameAs': [h for _, h in SOCIAL]}
def faq_ld(f): return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in f]}
def crumbs_ld(c): return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + '/' + p} for i, (n, p) in enumerate(c)]}
def faq_html(f): return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in f) + '</div>'
def crumbs(c): return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + ''.join(f'<li><a href="{u(p)}">{E(n)}</a></li>' for n, p in c[:-1]) + f'<li aria-current="page">{E(c[-1][0])}</li></ol></nav>'

PAGES = []
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.050 0C5.495 0 .160 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.890-5.335 11.893-11.893a11.821 11.821 0 00-3.480-8.413z"/></svg>'
def wa(text='Hello Sripath Foods, I have a question about your products.'): return f'https://wa.me/{WHATSAPP}?text={quote(text)}'
def wa_line(): return f'<br><a data-wa href="{wa()}" target="_blank" rel="noopener">Message us on WhatsApp</a>' if WHATSAPP else ''
def wa_float(path):
    n = next((c['name'].lower() for c in CASINGS if path == 'products/' + c['slug']), {'products/chemital-formulations': 'Chemital formulations', 'products/': 'dried ingredients', 'products/viskoteepak-casing': 'sausage casings'}.get(path, 'your products'))
    return f'<a class="wa-b" data-wa href="{wa("Hello Sripath Foods, I have a question about " + n + ".")}" target="_blank" rel="noopener" aria-label="Message us on WhatsApp">{WA_ICON}<span>WhatsApp</span></a>' if WHATSAPP else ''

def page(path, title, desc, body, ld=(), cls='', kind='website', image='og.jpg', index=True, date=None):
    out = path + 'index.html' if path == '' or path.endswith('/') else path + '.html'
    full = title if 'Sripath' in title or len(title) > 48 else title + ' | Sripath Foods'
    canon = f'{SITE}/{path}'
    graph = json.dumps({'@context': 'https://schema.org', '@graph': [ORG, *ld]}, ensure_ascii=False).replace('</', '<\\/')
    t = f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="{'index,follow,max-image-preview:large' if index else 'noindex'}">{f'<link rel="canonical" href="{canon}">' if index else ''}
<meta property="og:site_name" content="Sripath Foods"><meta property="og:type" content="{kind}"><meta property="og:locale" content="en_IN"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/assets/img/{image}">
<meta name="twitter:card" content="summary_large_image">{f'<meta property="article:published_time" content="{date}">' if date else ''}
<meta name="theme-color" content="#74992F"><link rel="icon" href="{img('favicon.png')}"><link rel="apple-touch-icon" href="{img('apple-touch-icon.png')}">
<link rel="preload" href="{u('assets/fonts/display.woff2')}" as="font" type="font/woff2" crossorigin><link rel="preload" href="{u('assets/fonts/body.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('assets/style.css')}">
<script type="application/ld+json">{graph}</script></head>
<body class="{cls}" data-base="{u('') if MODE=='upload' else '../'*CUR.count('/')}">{SPRITE}{nav()}<main id="main">{body}</main>{footer()}
{wa_float(path)}
<script src="{u('assets/search-index.js')}" defer></script><script src="{u('assets/site.js')}" defer></script><script src="{u('assets/chat.js')}" defer></script></body></html>'''
    fp = os.path.join(OUT, out); os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, 'w', encoding='utf8', newline='\n').write(t)
    if index: PAGES.append((path, date))
def start(path):
    global CUR; CUR = path + 'index.html' if path == '' or path.endswith('/') else path + '.html'

def tile(name, ph, cat):
    pic = f'<span class="pic"><img data-src="{img(ph+".webp")}" alt="{E(name)}" width="400" height="400"><noscript><img src="{img(ph+".webp")}" alt="{E(name)}"></noscript></span>'
    return f'<li class="tile" data-cat="{cat}">{pic}<span class="tile-n">{E(name)}</span>{save_btn(name)}</li>'

def all_posts():
    a = [dict(p, legacy=False) for p in POSTS]
    for s, m in META.items(): a.append(dict(LEGACY[s], slug=s, h1=m['h1'], date=m['date'], cat='Casings', legacy=True, html=open(f'{SRC}/legacy/{s}.html', encoding='utf8').read()))
    return sorted(a, key=lambda p: p['date'], reverse=True)

def sample_section():
    return f'''<section class="ask" id="contact"><div class="wrap ask-g"><div class="ask-t"><h2 id="samples">Tell us what you make. We will send something to test.</h2>
<p>Tap the heart on any product and it lands in your sample box here. Casing samples are free, 50 g each.</p>
<div class="sbox"><div class="sbox-h"><h3>Your sample box</h3><button type="button" class="hold" data-hold hidden><span>Hold to empty</span><span class="hold-f" aria-hidden="true">Hold to empty</span></button></div><p class="sbox-0" data-empty>Nothing here yet. You can still send a message, or start with one of these:</p><ul class="chips" data-box></ul><div class="starter" data-empty>{''.join(f'<button type="button" class="chip add" data-add="{c["name"]}">{c["name"]}</button>' for c in CASINGS)}</div></div>
<address class="where">{', '.join(ADDRESS)}<br><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a>{wa_line()}</address></div>
<form class="form" data-form novalidate><div class="two"><label>Your name<input name="name" autocomplete="name" required></label><label>Company<input name="company" autocomplete="organization" required></label></div>
<div class="two"><label>Email<input name="email" type="email" autocomplete="email" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<label>What do you make, and what do you need?<textarea name="message" rows="4" placeholder="For example: chicken frankfurters, 22 mm, about 2 tonnes a week"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="form-b"><button class="btn progress" type="submit"><span class="p-l">Request samples</span><span class="p-b" aria-hidden="true"></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.500 4.500 4.500L19 7.500"/></svg></button>{f'<button class="btn wa-f" type="button" data-wa-form="{WHATSAPP}">{WA_ICON}Send on WhatsApp</button>' if WHATSAPP else ''}</div><p class="form-s" role="status"></p></form></div></section>'''

# ------------------------------------------------------------ pages
def home():
    start('')
    chain = ''.join(f'''<li class="link{' on' if i==0 else ''}"><img src="{img(c['slug']+'.webp')}" alt="{E(c['name'])}: {E(', '.join(c['uses'][:2]).lower())}" style="object-position:{c['pos']}" loading="lazy" width="800" height="800"><div class="link-t"><h3><a href="{u('products/'+c['slug'])}">{c['short']}</a></h3><p>{E(c['line'])}</p><p class="link-b">{E(c['brand'])}</p></div></li>''' for i, c in enumerate(CASINGS))
    finder = json.dumps([dict(n=n, peel=p, eat=e) for n, p, e in FINDER], ensure_ascii=False).replace("'", '&#39;')
    cas = json.dumps({c['slug']: dict(n=c['name'], u=u('products/' + c['slug']), i=img(c['slug'] + '.webp')) for c in CASINGS}).replace("'", '&#39;')
    probs = ''.join(f'''<details name="prob"{' open' if i==0 else ''}><summary>{E(q)}</summary><div class="prob-b"><p>{E(d)}</p><dl>{''.join(f'<div><dt>{n}{save_btn("Chemital "+n)}</dt><dd>{E(t)}</dd></div>' for n,t in ps)}</dl></div></details>''' for i, (q, d, ps) in enumerate(PROBLEMS))
    tiles = ''.join(tile(n if k != 'fruit-powders' else n + ' powder', p, k) for k, s, t, d, items in INGREDIENTS for n, p in items if p)
    tabs = ''.join(f'<button type="button" role="radio" aria-checked="{"true" if i==0 else "false"}" data-v="{k}"{"" if i==0 else " tabindex=-1"}>{s}</button>' for i, (k, s, t, d, it) in enumerate(INGREDIENTS))
    P = all_posts(); lead, rest = P[0], P[1:4]
    shots = ''.join(f'<div class="shot {k}" data-shot="{k}" data-slot="{i}"><img src="{img(f)}" alt="{a}" width="1060" height="1060"{' fetchpriority="high"' if i == 0 else ''}></div>' for i, (k, f, a) in enumerate([
        ('all', 'stock-salami.webp', 'Sliced salami on a board with salt, pepper and rosemary'), ('casing', 'stock-linked-sausages.webp', 'Rows of linked sausages in their casings'),
        ('bind', 'stock-sausage-slices.webp', 'Smooth, firm slices of cooked sausage with parsley'), ('season', 'stock-spice-plate.webp', 'Herbs, spices, seeds and garlic on a brass plate')]))
    body = f'''
<section class="hero" data-layer="all"><div class="hero-t"><h1>We supply the casing, the binding and the seasoning.</h1>
<p class="lede">Sripath Foods brings ViskoTeepak sausage casings, Chemital formulations and dried food ingredients to manufacturers across India, from Coimbatore.</p>
<div class="acts"><a class="btn magnet" href="#samples"><span>Order free samples</span></a><a class="btn quiet" href="#finder">Find my casing</a></div>
<div class="layers"><div class="pills" role="radiogroup" aria-label="Show who supplies each part" data-pills="layer"><button type="button" role="radio" aria-checked="true" data-v="all">Finished</button><button type="button" role="radio" aria-checked="false" tabindex="-1" data-v="casing">Casing</button><button type="button" role="radio" aria-checked="false" tabindex="-1" data-v="bind">Binding</button><button type="button" role="radio" aria-checked="false" tabindex="-1" data-v="season">Seasoning</button></div>
<p class="layer-n" aria-live="polite"><span data-for="all">Three parts, one supplier. Pick one to see who makes it.</span><span data-for="casing" hidden><b>ViskoTeepak.</b> We are its exclusive importer and distributor in India.</span><span data-for="bind" hidden><b>Chemital, Spain.</b> Proteins, fibres and preservatives that keep water and flavour in.</span><span data-for="season" hidden><b>Sripath Foods.</b> Over 100 dried vegetables, herbs, spices and fruit powders.</span></p></div></div>
<div class="hero-s"><div class="stage">{shots}</div></div></section>

<section class="casings" id="casings"><div class="wrap"><div class="head"><h2>Four casings, one source</h2><p>ViskoTeepak supplies around 90 countries. In India, its collagen, cellulose, fibrous and plastic casings come through us.</p></div></div>
<ul class="chain" data-chain>{chain}</ul></section>

<section class="finder" id="finder" data-finder='{finder}' data-casings='{cas}'><div class="wrap"><h2>What are you making?</h2>
<div class="pills wrapped" role="radiogroup" aria-label="Product" data-pills="product">{''.join(f'<button type="button" role="radio" aria-checked="{"true" if i==0 else "false"}" data-v="{i}"{"" if i==0 else " tabindex=-1"}>{n}</button>' for i,(n,_,_) in enumerate(FINDER))}</div>
<label class="toggle"><input type="checkbox" role="switch" data-eat><span class="track"><span class="thumb"></span></span><span>The skin gets eaten</span></label>
<div class="answer" aria-live="polite"><div class="answer-i"><img src="{img('cellulose-casing.webp')}" alt="" width="400" height="400" loading="lazy"></div><div><p class="answer-n"><b>{FINDER[0][1][1]}</b> <span>Cellulose casing</span></p><p class="answer-w">{FINDER[0][1][2]}</p><p class="answer-a"><a class="btn small" href="{u('products/cellulose-casing')}">See the specification</a><button type="button" class="btn small quiet" data-add="Cellulose casing">Add to sample box</button></p></div></div></div></section>

<section class="chem" id="formulations"><div class="wrap chem-g"><div class="chem-l"><h2>What is going wrong with the batch?</h2><p>Chemital has worked on meat formulation in Spain since 1987. Start from the fault, and see which of its products address it.</p><img class="petri" src="{img('stock-sausage-slices.webp')}" alt="Smooth, firm slices of cooked sausage with parsley" width="1060" height="1060" loading="lazy"><a class="btn white" href="{u('products/chemital-formulations')}">See all Chemital products</a></div><div class="probs">{probs}</div></div></section>

<section class="ingr" id="ingredients"><div class="wrap"><div class="head"><h2>The part people taste</h2><p>Dehydrated vegetables, herbs, spices and fruit powders, from 10 kg per product. Drag the row, or pick a group.</p></div><div class="pills" role="radiogroup" aria-label="Ingredient group" data-pills="cat">{tabs}</div></div>
<ul class="strip" data-strip tabindex="0" aria-label="Ingredients">{tiles}</ul><div class="wrap"><a class="btn dark" href="{u('products/')}">Browse all {sum(len(x[4]) for x in INGREDIENTS)} ingredients</a></div></section>

<section class="order" id="ordering"><div class="wrap"><h2>From sample to regular supply</h2><ol class="steps"><li><h3>Ask</h3><p>Tell us the product, the process and the size. We suggest a casing or ingredient that fits.</p></li><li><h3>Test</h3><p>We send a free 50 g casing sample. Run it on your own line before you spend anything.</p></li><li><h3>Order</h3><p>Start with one box of casing, or 10 kg of an ingredient. Delivery usually takes 1 to 8 days.</p></li></ol>
<div class="tbl"><table><caption>Ordering at a glance</caption><thead><tr><th scope="col"></th><th scope="col">Sausage casings</th><th scope="col">Dried ingredients</th></tr></thead><tbody><tr><th scope="row">Minimum order</th><td>1 box</td><td>10 kg per product</td></tr><tr><th scope="row">Packing</th><td>Reels, strands, bundles or cut pieces</td><td>10 to 25 kg lined bags</td></tr><tr><th scope="row">Storage</th><td>Cool, dry, sealed</td><td>Dry and sealed, up to 12 months</td></tr><tr><th scope="row">Certified</th><td>GFSI, ISO 9001, Halal, Kosher</td><td>Ask us for current documents</td></tr></tbody></table></div></div></section>

<section class="reads"><div class="wrap"><div class="head"><h2>From the blog</h2><p><a href="{u('blog/')}">All articles</a></p></div><div class="reads-g"><a class="lead" href="{u('blog/'+lead['slug'])}"><img src="{img(lead['img']+'.webp')}" alt="" loading="lazy" width="800" height="800"><h3>{E(lead['h1'])}</h3><p>{E(lead['desc'])}</p></a><ul>{''.join(f'<li><a href="{u("blog/"+p["slug"])}"><img src="{img(p["img"]+".webp")}" alt="" loading="lazy" width="400" height="400"><div><h3>{E(p["short"])}</h3><time datetime="{p["date"]}">{nice(p["date"])}</time></div></a></li>' for p in rest)}</ul></div></div></section>
{sample_section()}
<section class="qs"><div class="wrap qs-g"><h2>Before you ask</h2>{faq_html(FAQ)}</div></section>'''
    page('', 'Sausage Casing Supplier in India | Sripath Foods', "India's exclusive ViskoTeepak casing importer. Collagen, cellulose, fibrous and plastic casings, meat formulations, spices and dried ingredients. Free samples.", body,
         [{'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'Sripath Foods', 'publisher': {'@id': SITE + '/#organization'}}, faq_ld(FAQ)], 'home')

def casing_page(c):
    path = 'products/' + c['slug']; start(path)
    cr = [('Home', ''), ('Casings', 'products/viskoteepak-casing'), (c['name'], path)]
    rel = [p for p in all_posts() if c['short'].lower() in (p['h1'] + p['desc']).lower()][:3]
    body = f'''<section class="phero red"><div class="wrap phero-g"><div>{crumbs(cr)}<h1>{c['name']}</h1><p class="lede">{E(c['lead'])}</p><div class="acts"><a class="btn white magnet" href="{u('#samples')}" data-add="{c['name']}"><span>Get a free sample</span></a></div></div><img class="round" src="{img(c['slug']+'.webp')}" alt="{c['name']} used for {E(', '.join(c['uses'][:2]).lower())}" width="800" height="800" style="object-position:{c['pos']}" fetchpriority="high"></div></section>
<section class="pbody"><div class="wrap pgrid"><div class="prose"><h2>What it is</h2><p>{E(c['body'])}</p><h2>Used for</h2><ul class="uses">{''.join(f'<li>{E(x)}</li>' for x in c['uses'])}</ul><h2>Types we supply</h2><dl class="types">{''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in c['types'])}</dl></div>
<aside class="spec"><h2>Specification</h2><dl>{''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in c['spec'])}</dl><button type="button" class="btn small" data-add="{c['name']}">Add to sample box</button></aside></div></section>
<section class="qs"><div class="wrap qs-g"><h2>Common questions</h2>{faq_html(c['faq'])}</div></section>
<section class="more"><div class="wrap"><h2>Other casings</h2><ul class="mini">{''.join(f'<li><a href="{u("products/"+o["slug"])}"><img src="{img(o["slug"]+".webp")}" alt="" width="400" height="400" loading="lazy"><b>{o["name"]}</b></a></li>' for o in CASINGS if o is not c)}</ul>{'<h2>Read more</h2><ul class="plain">'+''.join(f'<li><a href="{u("blog/"+p["slug"])}">{E(p["h1"])}</a></li>' for p in rel)+'</ul>' if rel else ''}</div></section>'''
    page(path, c['title'], c['desc'], body, [crumbs_ld(cr), faq_ld(c['faq'])], 'inner')

def casing_overview():
    path = 'products/viskoteepak-casing'; start(path); cr = [('Home', ''), ('Casings', path)]
    rows = [('Best for', ['Fresh links, snack sticks, smoked sausage', 'Skinless frankfurters, hot dogs', 'Salami, pepperoni, sliced meats', 'Cooked ham, pâté, cheese, butter']), ('Eaten or peeled', ['Eaten (Nippi) or peeled (Fibran)', 'Peeled', 'Peeled', 'Peeled']),
            ('Lets smoke in', ['Yes', 'Yes', 'Yes', 'No, except Permeable Series']), ('Chosen for', ['A natural-style bite', 'Clean peeling at speed', 'Steady diameter', 'Barrier and low weight loss']), ('Range', ['Nippi, Fibran', 'Wienie-Pak', 'ST, Max, Super Protect', 'Nova'])]
    f = [FAQ[0], FAQ[1], FAQ[5], FAQ[6]]
    body = f'''<section class="phero red"><div class="wrap phero-g"><div>{crumbs(cr)}<h1>ViskoTeepak casings in India</h1><p class="lede">Sripath Foods is ViskoTeepak's exclusive importer and distributor in India. Compare the four families here, then test a free sample on your line.</p><div class="acts"><a class="btn white magnet" href="{u('#finder')}"><span>Find my casing</span></a></div></div><img class="round" src="{img('hero-casings.webp')}" alt="Coloured ViskoTeepak cellulose casings with filled sausages" width="760" height="760"></div></section>
<section class="pbody"><div class="wrap"><h2>Side by side</h2><div class="tbl"><table class="cmp"><thead><tr><th scope="col"></th>{''.join(f'<th scope="col"><a href="{u("products/"+c["slug"])}"><img src="{img(c["slug"]+".webp")}" alt="" width="400" height="400">{c["short"]}</a></th>' for c in CASINGS)}</tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th>'+''.join(f'<td>{E(x)}</td>' for x in b)+'</tr>' for a,b in rows)}</tbody></table></div>
<div class="prose pad"><h2>Who makes them</h2><p>ViskoTeepak is one of the world's leading makers of cellulose, fibrous and plastic casings. Its fibrous casing is made in Hanko, Finland and Lommel, Belgium. Wienie-Pak cellulose casing is made in Lommel, and Nova plastic casing in Nuevo Laredo, Mexico. Collagen comes from specialist partners, Nippi and Fibran.</p></div></div></section>
<section class="qs"><div class="wrap qs-g"><h2>Common questions</h2>{faq_html(f)}</div></section>'''
    page(path, 'ViskoTeepak Casing Supplier in India', 'Compare ViskoTeepak collagen, cellulose, fibrous and plastic sausage casings side by side. Exclusive India importer, based in Coimbatore. Free 50 g samples.', body, [crumbs_ld(cr), faq_ld(f)], 'inner')

def chem_page(P):
    path = 'products/chemital-formulations'; start(path); cr = [('Home', ''), ('Formulations', path)]
    body = f'''<section class="phero blue"><div class="wrap phero-g"><div>{crumbs(cr)}<h1>Chemital formulations for meat and food</h1><p class="lede">Preservatives, proteins, fibres, antioxidants and seasonings from Spanish specialist Chemital, supplied in India by Sripath Foods.</p><div class="acts"><a class="btn white magnet" href="{u('#contact')}"><span>Ask about a product</span></a></div></div><img class="round" src="{img('stock-sausage-slices.webp')}" alt="Smooth, firm slices of cooked sausage with parsley" width="1060" height="1060"></div></section>
<section class="pbody"><div class="wrap">{''.join(f'<div class="fault"><div><h2>{E(q)}</h2><p>{E(d)}</p></div><dl class="types">'+''.join(f'<div><dt>{n}{save_btn("Chemital "+n)}</dt><dd>{E(t)}</dd></div>' for n,t in ps)+'</dl></div>' for q,d,ps in PROBLEMS)}
<div class="fault"><div><h2>Flavour, colour and complete mixes</h2><p>For finishing the recipe, or for replacing several ingredients with one bag.</p></div><dl class="types">{''.join(f'<div><dt>{n}{save_btn("Chemital "+n)}</dt><dd>{E(t)}</dd></div>' for n,t in CHEM_MORE)}</dl></div>
<div class="prose pad"><h2>About Chemital</h2><p>Chemital was founded in 1987 and has been part of the Massó group since 2013. It runs its own microbiology, R&amp;D and quality laboratories, and tests formulations under real process conditions.</p><p>Additive limits differ by product category. Tell us what you make and we will check the right grade and documents with Chemital before you trial it.</p></div></div></section>
<section class="more"><div class="wrap"><h2>Read before your next trial</h2><ul class="mini">{''.join(f'<li><a href="{u("blog/"+q["slug"])}"><img src="{img(q["img"]+".webp")}" alt="" width="400" height="400" loading="lazy"><b>{E(q["short"])}</b></a></li>' for q in P if q["cat"] == "Formulation")}</ul></div></section>'''
    page(path, 'Chemital Food Formulations in India', 'Chemital preservatives, phosphates, fibres, proteins, antioxidants and seasonings for meat processors in India, listed by the problem they solve.', body, [crumbs_ld(cr)], 'inner')

def catalogue():
    path = 'products/'; start(path); cr = [('Home', ''), ('Ingredients', path)]
    sec = ''.join(f'''<section class="cat" id="{k}" data-group><div class="cat-h"><h2>{t}</h2><p>{E(d)}</p></div><ul class="grid">{''.join(tile(n, p, k) for n,p in it if p)}</ul><ul class="names">{''.join(f'<li data-name>{E(n)}{save_btn(n + (" powder" if k=="fruit-powders" else ""))}</li>' for n,p in it if not p)}</ul></section>''' for k, s, t, d, it in INGREDIENTS)
    body = f'''<section class="phero green"><div class="wrap">{crumbs(cr)}<h1>Dried ingredients, by the bag</h1><p class="lede">{sum(len(x[4]) for x in INGREDIENTS)} vegetables, herbs, spices and fruit powders. Minimum 10 kg per product, 12-month shelf life.</p><label class="filter">Filter the list<input type="search" data-filter placeholder="Type an ingredient, such as onion"></label><nav class="jump" aria-label="Groups">{''.join(f'<a href="#{k}">{s}</a>' for k,s,t,d,i in INGREDIENTS)}</nav></div></section>
<div class="wrap cats">{sec}<p class="none" data-none hidden>Nothing matches that. Try a shorter word, or <a href="{u('#contact')}">ask us for it</a>. We source more than we list.</p></div>'''
    page(path, 'Dehydrated Vegetables, Spices & Fruit Powders Supplier', 'Bulk dehydrated vegetables, dried herbs, spices and spray dried fruit powders from Coimbatore. Over 100 ingredients, 10 kg minimum, 12-month shelf life.', body, [crumbs_ld(cr)], 'inner')

def toc_ids(h):
    toc = []
    def f(m):
        t = re.sub('<[^>]+>', '', m.group(1)).strip(); i = slug(html.unescape(t)); toc.append((i, t)); return f'<h2 id="{i}">{t}</h2>'
    return re.sub(r'<h2>(.*?)</h2>', f, h, flags=re.S), toc
def clean_legacy(h):
    h = h.replace('<i></i>', '')
    h = re.sub(r'<li>\s*([^<]{8,220}\?)\s*<p>(.*?)</p>\s*</li>', r'<li class="qa"><h3>\1</h3><p>\2</p></li>', h, flags=re.S)
    h = re.sub(r'<h3><a href="">(.*?)</a></h3>', r'<h3>\1</h3>', h); h = re.sub(r'<a href="">(.*?)</a>', r'\1', h, flags=re.S)
    h = re.sub(r'(?:<p>•\s*(.*?)</p>\s*)+', lambda m: '<ul>' + re.sub(r'<p>•\s*(.*?)</p>', r'<li>\1</li>', m.group(0), flags=re.S) + '</ul>', h, flags=re.S)
    h = re.sub(r'<h1>.*?</h1>', '', h, flags=re.S)
    def fix(m):
        a = m.group(1).replace(SITE, '')
        if a.startswith('/#contact') : return f'href="{u("#contact")}"'
        if a.startswith('/') : return f'href="{u(a[1:].replace(".php", ""))}"'
        return m.group(0)
    return re.sub(r'href="([^"]+)"', fix, h)

def article(p, P):
    path = 'blog/' + p['slug']; start(path); cr = [('Home', ''), ('Blog', 'blog/'), (p['short'], path)]
    h = clean_legacy(p['html']) if p['legacy'] else links(p['html']); h, toc = toc_ids(h)
    h = h.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
    if '<li class="qa">' in h and 'frequently-asked' not in h: h = h.replace('<ul> <li class="qa">', '<h2>Common questions</h2><ul> <li class="qa">', 1)
    mins = max(2, round(len(re.sub('<[^>]+>', ' ', h).split()) / 220)); i = P.index(p); more = [q for q in P if q is not p and q['cat'] == p['cat']][:2] or P[:2]
    if len(more) < 3: more += [q for q in P if q is not p and q not in more][:3 - len(more)]
    cta = f'''<div class="endcta"><p><b>Working on this now?</b> Tell us the product and the process, and we will suggest a Chemital formulation.</p><a class="btn" href="{u('#contact')}">Ask about your product</a></div>''' if p['cat'] == 'Formulation' else f'''<div class="endcta"><p><b>Want to test it on your own line?</b> We send free 50 g casing samples across India.</p><a class="btn" href="{u('#samples')}">Order free samples</a></div>'''
    body = f'''<article><header class="art-h"><div class="wrap art-hg"><div>{crumbs(cr)}<h1>{E(p['h1'])}</h1><p class="by">By Sripath Foods, <time datetime="{p['date']}">{nice(p['date'])}</time>. {mins} minute read.</p></div><img class="round" src="{img(p['img']+'.webp')}" alt="" width="400" height="400"></div></header>
<div class="wrap art-g"><nav class="toc" aria-label="In this article"><p>In this article</p><ol>{''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in toc)}</ol></nav><div class="prose art">{h}{cta}</div></div></article>
<section class="more"><div class="wrap"><h2>Keep reading</h2><ul class="mini">{''.join(f'<li><a href="{u("blog/"+q["slug"])}"><img src="{img(q["img"]+".webp")}" alt="" width="400" height="400" loading="lazy"><b>{E(q["short"])}</b></a></li>' for q in more)}</ul></div></section>'''
    ld = {'@type': 'BlogPosting', 'headline': p['h1'][:110], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'], 'author': {'@id': SITE + '/#organization'}, 'publisher': {'@id': SITE + '/#organization'}, 'mainEntityOfPage': f'{SITE}/{path}', 'image': f'{SITE}/assets/img/{p["img"]}.webp', 'inLanguage': 'en-IN'}
    page(path, p['title'], p['desc'], body, [crumbs_ld(cr), ld], 'inner article', 'article', p['img'] + '.webp', date=p['date'])

def blog(P):
    start('blog/'); cr = [('Home', ''), ('Blog', 'blog/')]; a = P[0]
    body = f'''<section class="phero plain"><div class="wrap">{crumbs(cr)}<h1>Notes from the line</h1><p class="lede">Practical guides to casings, formulation and dried ingredients, written for people who run production.</p></div></section>
<section class="bl"><div class="wrap"><a class="bl-lead" href="{u('blog/'+a['slug'])}"><img src="{img(a['img']+'.webp')}" alt="" width="800" height="800"><div><h2>{E(a['h1'])}</h2><p>{E(a['desc'])}</p><time datetime="{a['date']}">{nice(a['date'])}</time></div></a>
<ul class="bl-l">{''.join(f'<li><a href="{u("blog/"+p["slug"])}"><img src="{img(p["img"]+".webp")}" alt="" width="400" height="400" loading="lazy"><div><h2>{E(p["h1"])}</h2><p>{E(p["desc"])}</p><time datetime="{p["date"]}">{nice(p["date"])}</time></div></a></li>' for p in P[1:])}</ul></div></section>'''
    page('blog/', 'Sausage Casing & Food Ingredient Guides', 'Guides for Indian food manufacturers: choosing sausage casings, fixing bursting and wrinkling, functional ingredients, and dried vegetable and fruit powders.', body, [crumbs_ld(cr), {'@type': 'Blog', 'name': 'Sripath Foods blog', 'url': SITE + '/blog/'}], 'inner')

def legal(path, t, f):
    start(path); h = open(f'{SRC}/legacy/{f}', encoding='utf8').read(); h, _ = toc_ids(clean_legacy(h))
    page(path, t, f'{t} for sripathfoods.com, the website of Sripath Foods, Coimbatore.', f'<section class="phero plain"><div class="wrap"><h1>{t}</h1><p class="lede">Last updated 31 July 2026</p></div></section><div class="wrap"><div class="prose pad">{h}</div></div>', cls='inner')

def search_index(P):
    r = [dict(t=c['name'], s=c['brand'], u='products/' + c['slug'], k=' '.join(c['uses'] + [x[0] for x in c['types']])) for c in CASINGS]
    r += [dict(t=n, s='Chemital', u='products/chemital-formulations', k=d) for _, _, ps in PROBLEMS for n, d in ps] + [dict(t=n, s='Chemital', u='products/chemital-formulations', k=d) for n, d in CHEM_MORE]
    r += [dict(t=n + (' powder' if k == 'fruit-powders' else ''), s=t, u='products/#' + k, k='') for k, s, t, d, it in INGREDIENTS for n, p in it]
    r += [dict(t=p['short'], s='Article', u='blog/' + p['slug'], k=p['h1']) for p in P]
    for x in r: x['u'] = u(x['u'])
    return 'window.SF_INDEX=' + json.dumps(r, ensure_ascii=False)

def chat_data(P):
    """every fact the chat assistant may use, taken from data.py"""
    C = {c['slug']: c for c in CASINGS}; kb = []; T = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
    def e(q, a, k='', l=None, **x): kb.append(dict(q=T(q), a=T(a), k=k, **({'l': l} if l else {}), **x))
    for q, a in FAQ: e(q, a.replace('No. ViskoTeepak makes them.', 'ViskoTeepak makes the casings.'), {'What is the minimum order?': 'minimum quantity small order box kg', 'Can I test a casing before I buy?': 'free sample first', 'How long does delivery take?': 'days time india city chennai mumbai delhi bangalore kerala', 'How are ingredients packed?': 'polypropylene weight kg', 'Are the casings Halal certified?': 'kosher iso gfsi haccp food safety eu usa'}.get(q, ''))
    for c in CASINGS:
        l = ['See ' + c['name'].lower(), u('products/' + c['slug'])]; n = c['name']; nl = n.lower()
        e(f'What is {nl}?', c['lead'] + ' Used for ' + ', '.join(c['uses']).lower() + '.', c['brand'], l, add=n, c=n)
        for a, b in c['types']: e(a, f'{a}: {b}', nl, l, add=n, c=n)
        for a, b in c['spec']:
            if a not in ('Minimum order', 'Certification'): e(f'{nl} {a}', f'{n}, {a.lower()}: {b}.', 'size calibre range' if a in ('Diameter', 'Calibre', 'Range') else '', l, c=n)
        sz = [b for a, b in c['spec'] if a in ('Diameter', 'Calibre', 'Range', 'Size', 'Calibres')]
        kb.append(dict(q='', a=f'{n} sizes: {sz[0]}. We confirm the exact size for your product before you order.' if sz else f'We confirm the size of {nl} for your product before you order.', k='', s=n, l=l))
        for a, b in c['faq']: e(a, b, nl, l, c=n)
    ch = u('products/chemital-formulations')
    for _, _, ps in PROBLEMS:
        for n, d in ps: e(n, f'{n}, from Chemital: {d}', 'chemital formulation', ['See all formulations', ch], add='Chemital ' + n)
    for n, d in CHEM_MORE: e(n, f'{n.capitalize()}, from Chemital: {d}', 'chemital formulation', ['See all formulations', ch], add='Chemital ' + n)
    for p in P: e(p['h1'], f"We have an article on this. {p['desc']}", p['short'] + ' ' + p.get('keys', ''), ['Read: ' + p['short'], u('blog/' + p['slug'])])
    e('Where is your office address?', 'Sripath Foods, ' + ', '.join(ADDRESS) + '.', 'coimbatore visit map tamil nadu')
    e('Who is Sripath Foods? What does the company do?', 'Sripath Foods supplies ViskoTeepak sausage casings, Chemital formulations and dried food ingredients to manufacturers across India, from Coimbatore.', 'about business profile')
    e('Who is ViskoTeepak?', 'ViskoTeepak makes the sausage casings we supply: collagen, cellulose, fibrous and plastic. We are its exclusive importer and distributor in India.', 'visko teepak brand maker', ['Compare all four casings', u('products/viskoteepak-casing')])
    e('Do you supply natural casing, gut or intestine?', 'We do not list natural casing. The casings we supply are collagen, cellulose, fibrous and plastic. Collagen is the one that can be eaten with the sausage.', 'natural hog sheep animal', ['Compare all four casings', u('products/viskoteepak-casing')])
    e('Who is Chemital?', 'Chemital is a Spanish specialist in meat formulation. We supply its preservatives, proteins, fibres, antioxidants and seasonings in India.', 'brand spain', ['See all formulations', ch])
    e('How do I order?', 'Tell us the product, the process and the size, and we suggest a casing or ingredient. You test a free 50 g casing sample, then start with one box of casing or 10 kg of an ingredient.', 'place buy process steps', ['Open the enquiry form', '/#contact' if MODE == 'upload' else 'index.html#contact'])
    fd = lambda x: x and dict(c=C[x[0]]['name'], v=x[1], w=x[2], u=u('products/' + x[0]))
    d = dict(wa=WHATSAPP, phone=PHONE, tel=TEL, contact=u('#contact') if MODE == 'upload' else 'index.html#contact', list=u('products/'), chem=ch, kb=kb,
        finder=[dict(n=n, peel=fd(a), eat=fd(b)) for n, a, b in FINDER], faults=[dict(q=q, d=x, p=ps) for q, x, ps in PROBLEMS],
        ing=[dict(n=n + (' powder' if k == 'fruit-powders' else '')) for k, s, t, x, it in INGREDIENTS for n, p in it])
    return 'window.SF_CHAT=' + json.dumps(d, ensure_ascii=False)

for MODE in ('preview', 'upload'):
    OUT = f'{ROOT}/website-{MODE}'; shutil.rmtree(OUT, ignore_errors=True); PAGES = []
    os.makedirs(OUT + '/assets'); shutil.copytree(f'{SRC}/img', OUT + '/assets/img', ignore=shutil.ignore_patterns('hero-salami*', 'hero-sliced*', 'hero-chilli*')); shutil.copytree(f'{SRC}/fonts', OUT + '/assets/fonts')
    for f in ('style.css', 'site.js', 'chat.js'): shutil.copy(f'{SRC}/{f}', OUT + '/assets/' + f)
    P = all_posts(); home(); casing_overview(); chem_page(P); catalogue(); blog(P)
    for c in CASINGS: casing_page(c)
    for p in P: article(p, P)
    legal('privacy-policy', 'Privacy policy', 'privacy.html'); legal('terms-and-conditions', 'Terms and conditions', 'terms.html')
    start('404'); page('404', 'Page not found', 'This page does not exist.', f'<section class="phero plain"><div class="wrap"><h1>That page has been sliced off.</h1><p class="lede">The address is wrong or the page has moved.</p><div class="acts"><a class="btn" href="{u("")}">Go to the homepage</a><a class="btn quiet" href="{u("products/")}">Browse ingredients</a></div></div></section>', index=False, cls='inner')
    CUR = ''; open(OUT + '/assets/search-index.js', 'w', encoding='utf8').write(search_index(P))
    open(OUT + '/assets/chat-data.js', 'w', encoding='utf8').write(chat_data(P))
    if MODE == 'upload':
        today = datetime.date.today().isoformat()
        open(OUT + '/sitemap.xml', 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{p}</loc><lastmod>{d or today}</lastmod></url>\n' for p, d in PAGES) + '</urlset>\n')
        open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
        open(OUT + '/.htaccess', 'w', newline='\n').write('''DirectoryIndex index.html
DirectorySlash On
ErrorDocument 404 /404.html
Options -Indexes
RewriteEngine On
# old addresses from the previous site
RewriteRule ^index\\.php$ / [R=301,L]
RewriteRule ^blog/index\\.php$ /blog/ [R=301,L]
RewriteRule ^(blog/[a-z0-9-]+|privacy-policy|terms-and-conditions)\\.php$ /$1 [R=301,L]
# clean addresses
RewriteCond %{THE_REQUEST} \\s/+(.*?)index\\.html[\\s?]
RewriteRule ^ /%1 [R=301,L]
RewriteCond %{THE_REQUEST} \\s/+(.+?)\\.html[\\s?]
RewriteRule ^ /%1 [R=301,L]
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.+)$ $1.html [L]
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 6 months"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType text/css "access plus 1 week"
ExpiresByType text/javascript "access plus 1 week"
</IfModule>
''')
    print(MODE, len(PAGES), 'pages')
