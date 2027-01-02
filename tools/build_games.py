#!/usr/bin/env python3
"""Собирает страницы игр в apps/ из tools/games.json, обновляет sitemap.xml и проверяет результат.

python3 -I tools/build_games.py
Игра вышла: поставить true у play или rustore и запустить снова."""
import json, re, sys
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent.parent
apps = root / "apps"
base = "https://antiglobalist.github.io/apps-public-pages/"
data = json.loads((root / "tools/games.json").read_text())
games = data["games"]
W, H = 540, 960

T = {
    "ru": dict(
        file="index.html", other="en", switch="English", brand="Antik Apps", games="Все игры",
        title="Игры для Android: три в ряд, головоломки, рыбалка | Antik Apps",
        description="Уютные игры для Android: три в ряд, слияние мячей, сортировка, головоломка про машины и рыбалка. Бесплатно, без интернета, на 10 языках.",
        h1="Уютные игры для Android",
        lead="Три в ряд, сортировка, старые машины и тихая рыбалка. Играть можно бесплатно и без интернета, на десяти языках.",
        play=("Установить из Google Play", "Скоро в Google Play"), rustore=("Установить из RuStore", "Скоро в RuStore"), soon="Скоро в Google Play и RuStore",
        shots="Как это выглядит", about="Об игре", rest="Другие игры", more="Подробнее об игре",
        facts=[("Цена", "Бесплатно, с рекламой"), ("Устройство", "Android 8.1 и новее"), ("Интернет", "Не нужен"), ("Языки", "Русский, английский, испанский, португальский, немецкий, французский, итальянский, турецкий, польский, индонезийский")],
        policy="Политика конфиденциальности", dev="О разработчике", devurl="about-dev/ru/",
        old=("Candy Crush - Сочный матч", "Три в ряд с фруктами. Уже можно установить.")),
    "en": dict(
        file="index-en.html", other="ru", switch="Русский", brand="Antik Apps", games="All games",
        title="Android Games: Match 3, Puzzles and Fishing | Antik Apps",
        description="Cozy games for Android: match 3, merge, color sort, a nuts and bolts puzzle and calm fishing. Free to play, no internet needed, in 10 languages.",
        h1="Cozy games for Android",
        lead="Match 3, sorting, old cars and quiet fishing. Free to play, no internet needed, in ten languages.",
        play=("Install from Google Play", "Coming soon to Google Play"), rustore=("Install from RuStore", "Coming soon to RuStore"), soon="Coming soon to Google Play and RuStore",
        shots="What it looks like", about="About the game", rest="More games", more="More about the game",
        facts=[("Price", "Free, with ads"), ("Device", "Android 8.1 or later"), ("Internet", "Not needed"), ("Languages", "English, Russian, Spanish, Portuguese, German, French, Italian, Turkish, Polish, Indonesian")],
        policy="Privacy policy", dev="About the developer", devurl="about-dev/",
        old=("Candy Crush - Juicy", "Match 3 with fruit. Available now.")),
}
OLD = dict(slug="candy-crush", rustore="https://www.rustore.ru/catalog/app/com.antik.candy")


def url(lang, slug=""):
    return base + "apps/" + (slug + "/" if slug else "") + ("" if lang == "ru" else "index-en.html")


def stores(g, lang):
    t, out = T[lang], []
    if not g["play"] and not g["rustore"]: return f'<div class="stores"><span class="store soon">{t["soon"]}</span></div>'
    for key, link in (("play", f"https://play.google.com/store/apps/details?id={g['package']}&amp;hl={lang}"), ("rustore", f"https://www.rustore.ru/catalog/app/{g['package']}")):
        out.append(f'<a class="store" href="{link}" rel="noopener">{t[key][0]}</a>' if g[key] else f'<span class="store soon">{t[key][1]}</span>')
    return f'<div class="stores">{"".join(out)}</div>'


def shot(g, lang, n, up="", eager=False):
    alt = f'{g[lang]["name"]}: {g[lang]["shots"][n - 1]}'
    return f'<img class="shot" src="{up}assets/{lang}-{n}.webp" width="{W}" height="{H}" alt="{escape(alt, True)}"{"" if eager else " loading=lazy"} decoding="async">'


def head(lang, title, description, here, image, ld, css, slug=""):
    e = lambda s: escape(s, True)
    ld = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    alt = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{url(k, slug)}">' for l, k in (("ru", "ru"), ("en", "en"), ("x-default", "en")))
    ico = f"{base}apps/{slug}/assets/icon-180.png" if slug else f"{base}apps/lampimoss/assets/icon-180.png"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{here}">{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Antik Apps">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{image}">
<meta property="og:locale" content="{"ru_RU" if lang == "ru" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{ico}">
<link rel="apple-touch-icon" href="{ico}">
<link rel="preload" href="{css}fonts/nunito-{"cyrillic" if lang == "ru" else "latin"}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}games.css">
<script type="application/ld+json">{ld}</script>
</head>
'''


def top(lang, home, other):
    t = T[lang]
    return f'''<header class="top">
<a class="brand" href="{home}">{t["brand"]}</a>
<a class="lang" href="{other}" hreflang="{t["other"]}" lang="{t["other"]}">{t["switch"]}</a>
</header>
'''


def foot(lang, up):
    t = T[lang]
    return f'''<footer class="foot">
<a href="{up}{"privacy.html" if lang == "ru" else "privacy-en.html"}">{t["policy"]}</a>
<a href="{up}../{t["devurl"]}">{t["dev"]}</a>
</footer>
</body>
</html>
'''


def listing(lang):
    t = T[lang]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t["h1"], "itemListElement": [{"@type": "ListItem", "position": i, "name": g[lang]["name"], "url": url(lang, g["slug"])} for i, g in enumerate(games, 1)]}
    out = head(lang, t["title"], t["description"], url(lang), f"{base}apps/games-cover.jpg", ld, "") + '<body class="list">\n' + top(lang, t["file"], T[t["other"]]["file"])
    out += f'<main>\n<div class="intro"><h1>{t["h1"]}</h1><p>{t["lead"]}</p></div>\n<div class="wall">\n'
    for i, g in enumerate(games):
        x, d = g[lang], f'{g["slug"]}/'
        two = shot(g, lang, 2, d) if i % 10 in (0, 6) else ""
        out += f'''<article class="panel" style="--c:{g["color"]};--t:{g["text"]}">
<div class="say">
<img class="icon" src="{d}assets/icon.webp" width="96" height="96" alt="">
<h2><a href="{d}{"" if lang == "ru" else t["file"]}">{escape(x["name"])}</a></h2>
<p>{escape(x["line"])}</p>
{stores(g, lang)}
</div>
<div class="phones">{shot(g, lang, 1, d, i < 2)}{two}</div>
</article>
'''
    name, line = t["old"]
    out += f'''<article class="panel strip" style="--c:#ffe3a3;--t:#4a2500">
<img class="icon" src="candy-crush/assets/icon-240.webp" width="96" height="96" alt="" loading="lazy">
<div class="say"><h2><a href="candy-crush/{"" if lang == "ru" else t["file"]}">{name}</a></h2><p>{line}</p></div>
<div class="stores"><a class="store" href="{OLD["rustore"]}" rel="noopener">{t["rustore"][0]}</a></div>
</article>
</div>
</main>
'''
    return out + foot(lang, "")


def page(g, lang):
    t, x, slug = T[lang], g[lang], g["slug"]
    long = ' class="long"' if re.search("[а-яё]{11}", x["name"].lower()) else ""
    here, cover = url(lang, slug), f'{base}apps/{slug}/assets/cover-{lang}.jpg'
    ld = {"@context": "https://schema.org", "@type": ["MobileApplication", "VideoGame"], "name": x["name"], "description": x["description"], "url": here, "image": cover,
          "screenshot": [f"{base}apps/{slug}/assets/{lang}-{n}.webp" for n in range(1, 6)], "operatingSystem": "Android 8.1+", "applicationCategory": "GameApplication", "gamePlatform": "Android",
          "inLanguage": ["ru", "en", "es", "pt", "de", "fr", "it", "tr", "pl", "id"], "author": {"@type": "Organization", "name": "Antik Apps", "url": base + "about-dev/"},
          "offers": {"@type": "Offer", "price": 0, "priceCurrency": "USD"}}
    links = [l for k, l in (("play", f"https://play.google.com/store/apps/details?id={g['package']}"), ("rustore", f"https://www.rustore.ru/catalog/app/{g['package']}")) if g[k]]
    if links: ld["installUrl"] = links[0]; ld["sameAs"] = links
    out = head(lang, x["title"], x["description"], here, cover, ld, "../", slug) + f'<body class="game" style="--c:{g["color"]};--t:{g["text"]}">\n<div class="world">\n'
    out += top(lang, "../" + ("" if lang == "ru" else t["file"]), T[t["other"]]["file"])
    out += f'''<main class="hero">
<div class="say">
<img class="icon" src="assets/icon.webp" width="128" height="128" alt="">
<h1{long}>{escape(x["name"])}</h1>
<p class="line">{escape(x["line"])}</p>
<p>{escape(x["lead"])}</p>
{stores(g, lang)}
</div>
<div class="phones">{shot(g, lang, 1, "", True)}{shot(g, lang, 2, "", True)}</div>
</main>
</div>
<section class="points" aria-label="{t["about"]}">
'''
    out += "".join(f"<div><h2>{escape(a)}</h2><p>{escape(b)}</p></div>\n" for a, b in x["points"])
    out += f'</section>\n<section class="more"><h2>{t["shots"]}</h2>\n<div class="row" tabindex="0" role="group" aria-label="{t["shots"]}">{"".join(shot(g, lang, n) for n in (3, 4, 5))}</div>\n</section>\n'
    out += '<section class="facts"><div>\n<dl>' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["facts"]) + f'</dl>\n{stores(g, lang)}\n</div></section>\n'
    out += f'<section class="rest"><h2>{t["rest"]}</h2>\n<ul>'
    out += "".join(f'<li><a href="../{o["slug"]}/{"" if lang == "ru" else t["file"]}"><img src="../{o["slug"]}/assets/icon.webp" width="96" height="96" alt="" loading="lazy">{escape(o[lang]["name"])}</a></li>' for o in games if o is not g)
    out += f'</ul>\n<p><a href="../{"" if lang == "ru" else t["file"]}">{t["games"]}</a></p></section>\n'
    return out + foot(lang, "../")


def policy(lang):
    """Текст лежит в tools/privacy-<язык>.html, владелец и почта — в уже опубликованной политике candy-crush."""
    t, name = T[lang], "privacy.html" if lang == "ru" else "privacy-en.html"
    old = (apps / "candy-crush" / name).read_text()
    mail = re.search(r"mailto:([^\"]+)", old).group(1)
    owner = re.search(r"(?:Data controller|Оператор[^:<]*|Владелец[^:<]*|Контролер[^:<]*|Контролёр[^:<]*):\s*(?:<[^>]+>)?\s*([^<\n]+)", old).group(1).strip()
    listed = ", ".join(escape(g[lang]["name"]) for g in games)
    y, m, d = map(int, data["updated"].split("-"))
    months = {"ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря", "en": "January February March April May June July August September October November December"}[lang].split()
    day = f"{d} {months[m - 1]} {y} года" if lang == "ru" else f"{months[m - 1]} {d}, {y}"
    body = (root / f"tools/privacy-{lang}.html").read_text()
    for key, value in (("GAMES", listed), ("OWNER", owner), ("MAIL", f'<a href="mailto:{mail}">{mail}</a>'), ("DATE", day)): body = body.replace("{{" + key + "}}", value)
    title = {"ru": "Политика конфиденциальности игр | Antik Apps", "en": "Privacy Policy for Our Games | Antik Apps"}[lang]
    text = {"ru": "Какие данные обрабатывают игры Antik Apps для Android, зачем, какие сервисы рекламы и аналитики в них есть и как отказаться.", "en": "What data Antik Apps games for Android process and why, which ad and analytics services they include, and how to opt out."}[lang]
    here = f"{base}apps/{name}"
    out = head(lang, title, text, here, f"{base}apps/games-cover.jpg", {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": here}, "")
    out = re.sub(r'<link rel="alternate" hreflang="(\w[\w-]*)" href="[^"]+">', lambda m: f'<link rel="alternate" hreflang="{m[1]}" href="{base}apps/privacy{"" if m[1] == "ru" else "-en"}.html">', out)
    return out + "<body>\n" + top(lang, "./" if lang == "ru" else t["file"], "privacy-en.html" if lang == "ru" else "privacy.html") + f'<main class="text">\n{body}</main>\n' + foot(lang, "")


def sitemap():
    path = root / "sitemap.xml"
    text = re.sub(r"  <!-- games -->.*?<!-- /games -->\n", "", path.read_text(), flags=re.S)
    block = "  <!-- games -->\n"
    for slug in [""] + [g["slug"] for g in games]:
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{url(l, slug)}"/>' for h, l in (("ru", "ru"), ("en", "en"), ("x-default", "en")))
        for lang in T: block += f"  <url>\n    <loc>{url(lang, slug)}</loc>\n    <lastmod>{data['updated']}</lastmod>{alt}\n  </url>\n"
    for name in ("privacy.html", "privacy-en.html"): block += f"  <url>\n    <loc>{base}apps/{name}</loc>\n    <lastmod>{data['updated']}</lastmod>\n  </url>\n"
    path.write_text(text.replace("</urlset>", block + "  <!-- /games -->\n</urlset>"))


def ratio(a, b):
    def lum(c):
        v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * r + .7152 * g + .0722 * b
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def check(files):
    bad = []
    seen = {}
    for g in games:
        if ratio(g["color"], g["text"]) < 4.5: bad.append(f'{g["slug"]}: текст плохо виден на цвете игры')
        for l in T:
            if len(g[l]["shots"]) != 5 or len(g[l]["points"]) != 3: bad.append(f'{g["slug"]} {l}: нужно 5 подписей и 3 пункта')
    for f in files:
        text = f.read_text(); name = f.relative_to(root)
        title = re.search(r"<title>(.*?)</title>", text).group(1); desc = re.search(r'name="description" content="(.*?)"', text).group(1)
        plain = lambda s: re.sub(r"&\w+;|&#\w+;", "x", s)
        if len(plain(title)) > 63: bad.append(f"{name}: title {len(plain(title))} знаков")
        if not 100 <= len(plain(desc)) <= 160: bad.append(f"{name}: описание {len(plain(desc))} знаков")
        for v in (title, desc):
            if v in seen: bad.append(f"{name}: повторяет {seen[v]}")
            seen[v] = name
        if text.count("<h1") != 1: bad.append(f"{name}: нужен один h1")
        if "store" not in text and "privacy" not in f.name: bad.append(f"{name}: нет установки")
        json.loads(re.search(r"ld\+json\">(.*?)</script>", text, re.S).group(1))
        for link in re.findall(r'(?:href|src|content)="([^"]+)"', text):
            link = link.split("#")[0]
            if link.startswith(base): p = root / link[len(base):]
            elif re.match(r"https?:|mailto:|[^/]*$", link) and not (f.parent / link).exists():
                if link.endswith((".html", ".webp", ".png", ".css")): bad.append(f"{name}: нет {link}")
                continue
            else: p = f.parent / link
            if p.is_dir(): p = p / "index.html"
            if link and not p.exists(): bad.append(f"{name}: нет {link}")
    for p in apps.glob("*/assets/*.webp"):
        if p.stat().st_size > 200_000: bad.append(f"{p.relative_to(root)}: тяжелее 200 КБ")
    return bad


files = []
for lang in T:
    f = apps / T[lang]["file"]; f.write_text(listing(lang)); files.append(f)
for g in games:
    for lang in T:
        f = apps / g["slug"] / T[lang]["file"]; f.write_text(page(g, lang)); files.append(f)
for lang, name in (("ru", "privacy.html"), ("en", "privacy-en.html")): (apps / name).write_text(policy(lang)); files.append(apps / name)
sitemap()
bad = check(files)
print("\n".join(bad) if bad else f"Готово: {len(files)} страниц, замечаний нет")
sys.exit(1 if bad else 0)
