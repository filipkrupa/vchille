#!/usr/bin/env python3
"""Statické SEO stránky pre vchille.sk generované z i18n/sk.json.

Spustenie z koreňa repa:  python3 -I scripts/build_seo.py
Vytvorí: sireny/, tiesnove-cisla/, evakuacna-batozina/, zasoby-na-krizu/,
co-robit-v-krize/, pre-skoly/, sitemap.xml. Texty berie z rovnakého zdroja ako web,
takže fakty sú všade rovnaké.
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = json.load(open(os.path.join(ROOT, 'i18n', 'sk.json'), encoding='utf-8'))
BASE = 'https://vchille.sk'
TODAY = datetime.date.today().isoformat()
E = html.escape


def logo_path():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r'const LOGO=`<svg[^>]*>(.*?)</svg>`', src, re.S)
    return m.group(1)


LOGO = logo_path()

PAGES = []  # (slug, title, nav label)

CSS = """
@font-face{font-family:A;src:url(/fonts/AtkinsonHyperlegibleNext-Regular.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:A;src:url(/fonts/AtkinsonHyperlegibleNext-Bold.woff2) format('woff2');font-weight:700;font-display:swap}
@font-face{font-family:A;src:url(/fonts/AtkinsonHyperlegibleNext-ExtraBold.woff2) format('woff2');font-weight:800;font-display:swap}
:root{color-scheme:light dark;--bg:#fff;--ink:#101418;--mut:#4a525a;--line:#d5d9de;--soft:#f4f5f7;--red:#c8102e;--redt:#b00d27}
@media (prefers-color-scheme:dark){:root{--bg:#101418;--ink:#f4f2ee;--mut:#b5b0a8;--line:#3a3f46;--soft:#1b1f24;--redt:#ff8a9a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 A,system-ui,sans-serif;letter-spacing:.01em}
a{color:inherit;text-underline-offset:3px}a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--red);outline-offset:3px}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header.top{border-bottom:1px solid var(--line)}header.top .wrap{display:flex;align-items:center;gap:12px;min-height:64px}
header.top a.brand{display:flex;min-height:44px;align-items:center;gap:10px;font-weight:800;text-decoration:none;font-size:20px}
header.top a.call{margin-left:auto;background:var(--red);color:#fff;font-weight:800;text-decoration:none;padding:10px 16px;border-radius:8px;min-height:44px;display:inline-flex;align-items:center}
nav.crumbs{font-size:15px;color:var(--mut);margin:20px 0 0}nav.crumbs a{color:var(--mut);display:inline-flex;align-items:center;min-height:44px}
h1{font-size:clamp(32px,6vw,48px);line-height:1.08;margin:12px 0 16px;font-weight:800;overflow-wrap:break-word}
h2{font-size:clamp(23px,4vw,28px);line-height:1.2;margin:40px 0 12px;font-weight:800}
h3{font-size:20px;margin:24px 0 6px}
p.lead{font-size:20px;color:var(--mut);margin:0 0 24px}
ul,ol{padding-left:1.3em}li{margin:6px 0}
.card{border:2px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}
.card.sos{border-color:var(--red)}
.sig{display:grid;gap:12px}.sig .card b{display:block;font-size:20px}.sig .card .t{color:var(--redt);font-weight:700}
table{border-collapse:collapse;width:100%;margin:12px 0}th,td{text-align:left;border-bottom:1px solid var(--line);padding:10px 8px;vertical-align:top}
td.n{font-weight:800;font-size:24px;white-space:nowrap}td.n a{text-decoration:none;display:inline-flex;align-items:center;min-height:44px;min-width:44px}
.cta{display:inline-flex;align-items:center;min-height:48px;background:var(--red);color:#fff;font-weight:800;text-decoration:none;padding:12px 20px;border-radius:8px;margin:8px 8px 0 0}
.cta.alt{background:transparent;color:var(--ink);border:2px solid var(--ink)}
details{border-top:1px solid var(--line);padding:12px 0}summary{font-weight:700;cursor:pointer;min-height:44px;display:flex;align-items:center}
.note{font-size:15px;color:var(--mut)}
ul.links{list-style:none;padding:0}ul.links li{margin:0}ul.links a{display:inline-flex;align-items:center;min-height:44px}
footer{border-top:1px solid var(--line);margin-top:56px;padding:24px 0 40px}footer ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:0 20px}footer li{margin:0}footer li a{display:inline-flex;align-items:center;min-height:44px}
footer .by{color:var(--ink);font-size:17px;margin-top:16px}
"""


def page(slug, title, desc, h1, lead, body, faq=None, kind='WebPage'):
    url = f'{BASE}/{slug}/'
    ld = [{
        '@context': 'https://schema.org', '@type': kind, 'name': title, 'url': url,
        'description': desc, 'inLanguage': 'sk', 'dateModified': TODAY,
        'isPartOf': {'@type': 'WebSite', 'name': 'Buď v chille', 'url': BASE + '/'},
        'author': {'@type': 'Person', 'name': 'Filip Krupa', 'brand': {'@type': 'Brand', 'name': 'IMMPIX'}},
        'isBasedOn': 'https://www.minv.sk/swift_data/source/images/co-robit-v-pripade-krizy-alebo-ozbrojeneho-konfliktu.pdf',
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Buď v chille', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': h1, 'item': url}]}]
    faq_html = ''
    if faq:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
        faq_html = '<h2 id="otazky">Časté otázky</h2>' + ''.join(
            f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq)
    ldj = '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    PAGES.append((slug, h1))
    return slug, f'''<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#101418">
<link rel="icon" href="/icon-180-v2.png">
<link rel="apple-touch-icon" href="/icon-180-v2.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Buď v chille">
<meta property="og:locale" content="sk_SK">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{BASE}/og-v2.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/AtkinsonHyperlegibleNext-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
{ldj}
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/"><svg viewBox="0 0 120 120" width="36" height="36" aria-hidden="true">{LOGO}</svg>Buď v chille</a><a class="call" href="tel:112">112</a></div></header>
<main class="wrap">
<nav class="crumbs" aria-label="Omrvinková navigácia"><a href="/">Buď v chille</a> › {E(h1)}</nav>
<h1>{E(h1)}</h1>
<p class="lead">{E(lead)}</p>
{body}
{faq_html}
<p class="note">Spracované podľa odporúčaní Ministerstva vnútra SR a civilnej ochrany. Pokyny úradov a záchranných zložiek majú vždy prednosť. Aktualizované {datetime.date.today().strftime('%-d. %-m. %Y')}.</p>
</main>
<footer><div class="wrap">
<nav aria-label="Témy"><ul>NAVLINKS</ul></nav>
<p class="by">Vytvoril <b>Filip Krupa</b> – <b>IMMPIX</b></p>
<p class="note">Nezávislý bezplatný projekt. Nie je to oficiálna stránka štátu.</p>
</div></footer>
</body>
</html>
'''


def li(items):
    return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'


def app(hash_, label, alt=False):
    return f'<a class="cta{" alt" if alt else ""}" href="/#{hash_}">{E(label)}</a>'


out = []
S = SK['sirens']
nums = SK['nums']

# 1. Sirény
body = '<div class="sig">' + ''.join(
    f'<div class="card{" sos" if i == 0 else ""}"><b>{E(n)}</b><span class="t">{E(t)}</span><p>{E(d)}</p></div>'
    for i, (n, t, d) in enumerate(S)) + '</div>'
body += '<h2>Čo urobiť hneď, keď zaznie siréna</h2>' + li([
    'Choď do najbližšej budovy, zatvor okná a dvere.',
    'Zapni rádio, televíziu alebo počúvaj obecný rozhlas. Po signáli vždy nasleduje hovorená informácia.',
    'Ak šoféruješ, zaparkuj a ukry sa v najbližšej budove.',
    'Pri ohrození vodou sa neukrývaj v pivnici, choď na vyššie miesto.',
    'Pri úniku nebezpečnej látky sa neukrývaj v pivnici ani v nízkom teréne.'])
body += app('domov', 'Otvoriť Buď v chille') + app('karty', 'Karty a čísla na tlač', True)
out.append(page('sireny', 'Sirény: čo znamenajú varovné signály a čo robiť | Buď v chille',
    'Všeobecné ohrozenie 2 min kolísavý tón, ohrozenie vodou 6 min stály tón, koniec ohrozenia 2 min stály tón. Čo robiť, keď zaznie siréna na Slovensku.',
    'Sirény: čo znamenajú varovné signály', 'Na Slovensku sú tri varovné signály a jedna skúška. Tu je, ako ich rozoznáš a čo urobiť.',
    body, faq=[
        ('Čo znamená kolísavý tón sirény?', 'Dvojminútový kolísavý tón je signál Všeobecné ohrozenie. Ukry sa v budove, zatvor okná a dvere a zapni rádio alebo televíziu. Rovnaký signál ohlasuje aj vzdušný poplach.'),
        ('Čo znamená stály tón sirény 6 minút?', 'Šesťminútový stály tón je signál Ohrozenie vodou. Choď na vyššie položené miesto, vypni plyn, vodu a elektrinu a neukrývaj sa v pivnici.'),
        ('Kedy je skúška sirén?', 'Skúška je dvojminútový stály tón, zvyčajne druhý piatok v mesiaci o 12:00. Býva vopred ohlásená.'),
        ('Ako sa líši koniec ohrozenia od skúšky?', 'Oba signály sú dvojminútový stály tón. Koniec ohrozenia zaznie bez opakovania po mimoriadnej udalosti a nasleduje hovorená informácia. Skúška je ohlásená a býva v pravidelný čas.'),
    ]))

# 2. Tiesňové čísla
rows = ''.join(f'<tr><td class="n"><a href="tel:{k}">{k}</a></td><td>{E(v)}</td></tr>' for k, v in nums.items())
body = f'<table><thead><tr><th>Číslo</th><th>Kto pomôže</th></tr></thead><tbody>{rows}</tbody></table>'
body += '<div class="card sos"><b>112 funguje vždy</b><p>Hovor je zadarmo, funguje aj bez kreditu a v celej EÚ. Ak nemôžeš hovoriť, pošli SMS na 112.</p></div>'
body += '<h2>Ako hovoriť s dispečerom</h2>' + li([
    'Povedz, čo sa stalo a kde presne si (obec, ulica, číslo, orientačný bod).',
    'Povedz, koľko je zranených a v akom sú stave.',
    'Nezavesuj ako prvý, dispečer ti môže dať pokyny.'])
body += '<h2>Ako to naučiť deti</h2><p>V detských materiáloch sú čísla ako obrázky: v čísle 150 je nula jazero pre hasičov, v 155 je vozíčkar pre záchranku a v 158 je osmička ako putá pre políciu.</p>'
body += app('karty', 'Karty s číslami na tlač') + app('tlac', 'Materiály pre deti', True)
out.append(page('tiesnove-cisla', 'Tiesňové čísla na Slovensku: 112, 150, 155, 158 | Buď v chille',
    'Tiesňové čísla Slovensko: 112 tiesňová linka, 150 hasiči, 155 záchranka, 158 polícia, 159 mestská polícia, 153 horská služba. Na tlač aj pre deti.',
    'Tiesňové čísla na Slovensku', 'Všetky dôležité čísla na jednom mieste, s kartou na tlač a pomôckou pre deti.',
    body, faq=[
        ('Aké je číslo na záchranku?', '155 je záchranná zdravotná služba. Môžeš volať aj jednotné európske číslo 112.'),
        ('Dá sa volať 112 bez kreditu?', 'Áno. Hovor na 112 je zadarmo a funguje aj bez kreditu. Na 112 sa dá poslať aj SMS.'),
        ('Aké je číslo na horskú záchrannú službu?', '153, prípadne aj 18 300.'),
    ]))

# 3. Evakuačná batožina
def clean(s):
    s = re.sub(r'\{w\} l na 3 dni \(2 l na osobu a deň\)', '2 l na osobu a deň, spolu 6 l na 3 dni', s)
    s = re.sub(r'pre \{n\} os\.:?\s*', '', s)
    s = re.sub(r'\{n\} ks,?\s*', '', s)
    return s.strip(' ,')
groups = {'do': ['b-dok', 'b-kop', 'b-hot', 'b-kar', 'b-kon'], 'fo': ['b-voda', 'b-jed', 'b-otv', 'b-fil'],
          'he': ['b-lie', 'b-lek', 'b-hyg', 'b-ruk'], 'li': ['b-cel', 'b-pb', 'b-rad', 'b-pis'],
          'cl': ['b-obl', 'b-tep', 'b-pla', 'b-obu', 'b-spa', 'b-fol'], 'to': ['b-noz', 'b-pas', 'b-zap', 'b-vre', 'b-pap', 'b-stit'],
          'ch': ['b-ple', 'b-hrc'], 'pe': ['b-kr']}
body = '<div class="card sos"><b>Koľko môže vážiť</b><p>Pri organizovanej evakuácii najviac 25 kg dospelý, 15 kg dieťa a k tomu 5 kg príručnej batožiny. Do úkrytu menej: do 15 kg dospelý, do 10 kg dieťa, jedlo na 3 dni.</p></div>'
for g, ids in groups.items():
    items = []
    for i in ids:
        n, d = SK['bi'][i]
        d = clean(d)
        items.append(n + (f' ({d})' if d else ''))
    body += f'<h2>{E(SK["bgrp"][g])}</h2>' + li(items)
body += '<h2>Čo nepatrí do úkrytu</h2>' + li(['Zbrane', 'Alkohol a iné návykové látky', 'Zapáchajúce a ľahko zápalné látky', 'Jedlo, ktoré sa rýchlo pokazí'])
body += '<p>V aplikácii si zoznam odškrtáš a množstvá sa prepočítajú podľa tvojej domácnosti.</p>' + app('batoh', 'Zbaliť batoh krok po kroku') + app('tlac', 'Zoznam na tlač', True)
out.append(page('evakuacna-batozina', 'Evakuačná batožina: čo zbaliť a koľko môže vážiť | Buď v chille',
    'Zoznam do evakuačnej batožiny podľa MV SR: doklady, lieky, voda a jedlo na 3 dni, svetlo, oblečenie. Limit 25 kg dospelý, 15 kg dieťa, 5 kg príručná.',
    'Evakuačná batožina: čo zbaliť', 'Kompletný zoznam podľa odporúčaní civilnej ochrany, rozdelený podľa toho, čo hľadáš ako prvé.',
    body, faq=[
        ('Koľko môže vážiť evakuačná batožina?', 'Pri organizovanej evakuácii najviac 25 kg u dospelého, 15 kg u dieťaťa a k tomu 5 kg príručnej batožiny.'),
        ('Aký je rozdiel medzi evakuačnou a úkrytovou batožinou?', 'Úkrytová je menšia: do 15 kg pre dospelého a do 10 kg pre dieťa, s jedlom na 3 dni. Evakuačná je na odchod z domu a môže mať 25 kg u dospelého.'),
        ('Ako označiť batožinu?', 'Štítkom s menom, adresou a telefónnym číslom.'),
    ]))

# 4. Zásoby
A = SK['adult']
body = '<h2>Voda</h2>' + li(A['water']) + '<h2>Jedlo</h2>' + li(A['food']) + '<h2>Čo nakúpiť</h2>' + li(A['buy']) + '<h2>Lieky, doklady, hotovosť</h2>' + li(A['med'])
body += '<div class="card"><b>Pravidlo troch</b><p>3 minúty bez vzduchu, 3 hodiny bez tepla v mraze, 3 dni bez vody, 3 týždne bez jedla. Preto ide najprv bezpečie a teplo, potom voda, až potom jedlo.</p></div>'
body += '<p>Kalkulačka v aplikácii spočíta vodu, kalórie a nákupný zoznam presne pre tvoju domácnosť.</p>' + app('zasoby', 'Spočítať zásoby pre moju domácnosť') + app('vybava', 'Výbava domácnosti', True)
out.append(page('zasoby-na-krizu', 'Núdzové zásoby: koľko vody a jedla mať doma | Buď v chille',
    'Koľko vody a jedla mať doma na krízu: 3 až 5 litrov vody na osobu a deň, pri výpadku prúdu zásoby aspoň na 14 dní. Nákupný zoznam a kalkulačka zadarmo.',
    'Núdzové zásoby doma', 'Koľko vody a jedla potrebuješ, čo kúpiť a ako to skladovať. Podľa odporúčaní MV SR.',
    body, faq=[
        ('Koľko vody mám mať doma na krízu?', '3 až 5 litrov na osobu a deň. Pri výpadku prúdu aspoň 4 litre: 2 na pitie a 2 na varenie a hygienu.'),
        ('Na koľko dní mám mať zásoby?', 'Pri výpadku prúdu aspoň na 14 dní pre celú domácnosť.'),
        ('Koľko hotovosti mať doma?', 'Približne dvojnásobok bežných týždenných výdavkov, v menších bankovkách.'),
    ]))

# 5. Čo robiť v kríze
body = '<h2>' + E(A['s6_t']) + '</h2><ol>' + ''.join(f'<li><b>{E(t)}.</b> {E(d)}</li>' for t, d in A['s6']) + '</ol>'
body += '<h2>' + E(A['how_t']) + '</h2>' + li(A['how']) + '<h2>' + E(A['room_t']) + '</h2>' + li(A['room'])
body += '<h2>' + E(A['ev_t']) + '</h2><h3>' + E(A['before']) + '</h3>' + li(A['before_l']) + '<h3>' + E(A['during']) + '</h3>' + li(A['during_l']) + '<h3>' + E(A['after']) + '</h3>' + li(A['after_l'])
M = SK['mind']
body += '<h2>' + E(M['g_t']) + '</h2>' + li(M['g'])
body += '<p>Nevieš, či zostať doma, alebo odísť? Rozhodovač ti to v pár otázkach ujasní.</p>' + app('rozhodovac', 'Zostať alebo odísť') + app('plan', 'Rodinný krízový plán', True)
out.append(page('co-robit-v-krize', 'Čo robiť v kríze: 6 krokov, úkryt a evakuácia | Buď v chille',
    'Čo robiť v kríze alebo pri ozbrojenom konflikte: 6 krokov, ako sa ukryť, úkrytová miestnosť, evakuácia pred, počas a po. Podľa brožúry MV SR.',
    'Čo robiť v prípade krízy', 'Stručne a pokojne: prvé kroky, úkryt, evakuácia a ako zvládnuť stres.', body))

# 6. Pre škôlky a školy
body = '<p>Bezplatné materiály na tlač, ktoré môžeš použiť na hodine, triednickej hodine alebo na nástenke. Sú zadarmo a v 15 jazykoch.</p>'
body += li(['Misia: Buď v chille! Hravá príručka malého záchranára pre deti.',
            'Jednostranové A4 zhrnutie pre materskú školu.',
            'Jednostranové A4 zhrnutie pre základnú školu: čísla, sirény, čo robiť, batoh.',
            'Karty s tiesňovými číslami a signálne karty do okna.',
            'Príručka pre domácnosť a rodinný list na vyplnenie.'])
body += '<h2>Pomôcky na zapamätanie čísel</h2>' + li(['150 hasiči: nula je jazero s vodou na hasenie.', '155 záchranka: druhá päťka je vozíčkar.', '158 polícia: osmička sú putá.'])
body += app('tlac', 'Stiahnuť materiály (PDF)') + app('karty', 'Karty a čísla', True)
out.append(page('pre-skoly', 'Krízová pripravenosť pre škôlky a školy – PDF | Buď v chille',
    'Bezplatné PDF pre materské a základné školy: príručka pre deti, A4 zhrnutia, tiesňové čísla s obrázkami na zapamätanie, sirény. V 15 jazykoch.',
    'Materiály pre škôlky a školy', 'Hravé a prehľadné tlačoviny o tiesňových číslach, sirénach a evakuácii pre deti.', body))

nav = ''.join(f'<li><a href="/{s}/">{E(h)}</a></li>' for s, h in PAGES) + '<li><a href="/">Aplikácia Buď v chille</a></li>'
for slug, doc in out:
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(doc.replace('NAVLINKS', nav))

urls = [('', '1.0', 'weekly')] + [(s + '/', '0.8', 'monthly') for s, _ in PAGES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n' for u, p, c in urls) + '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
json.dump([[s, h] for s, h in PAGES], open(os.path.join(ROOT, 'seo-pages.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('pages', [s for s, _ in PAGES])

# 404 pre GitHub Pages (noindex), rovnaký vzhľad ako témy
base404 = open(os.path.join(ROOT, 'sireny', 'index.html'), encoding='utf-8').read()
head, rest = base404.split('<main class="wrap">', 1)
_, foot = rest.split('</main>', 1)
head = re.sub(r'<title>.*?</title>', '<title>Stránka sa nenašla | Buď v chille</title>', head)
head = re.sub(r'<link rel="canonical"[^>]*>\n', '', head)
head = head.replace('index,follow,max-image-preview:large', 'noindex')
head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', head, flags=re.S)
head = re.sub(r'<meta (name="description"|property="og:[^"]*"|name="twitter:[^"]*")[^>]*>\n', '', head)
main404 = ('<main class="wrap"><h1>Táto stránka tu nie je</h1><p class="lead">Možno sa presunula. Pokračuj na aplikáciu alebo na jednu z tém.</p>'
           + app('domov', 'Otvoriť Buď v chille') + '<ul class="links">' + ''.join(f'<li><a href="/{s}/">{E(h)}</a></li>' for s, h in PAGES) + '</ul>'
           + '<div class="card sos"><b>Ide o život?</b><p>Volaj <a href="tel:112">112</a>.</p></div></main>')
open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(head + main404 + foot)
