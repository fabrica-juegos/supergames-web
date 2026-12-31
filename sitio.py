#!/usr/bin/env python3
"""Arma la web de los juegos en varios idiomas con los textos que ya están en Google Play.
Uso (desde fabrica/): python3 comun/web/sitio.py [carpeta]   Sale en .trabajo/sitio-juegos y se revisa solo al final.
Juego nuevo: una línea en JUEGOS. Idioma nuevo: una línea en IDIOMAS."""
import csv, html, json, pathlib, re, subprocess, sys, datetime
R = pathlib.Path(__file__).resolve().parent.parent.parent
S = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / ".trabajo/sitio-juegos"
BASE = "https://juegos.supertools.cl"
# dirección: carpeta, paquete, color
JUEGOS = {
 "tidysort": ("001-sort", "cl.supergames.tidysort", "#ff2bd6"), "waifus": ("002-waifus", "cl.supertools.waifus", "#7FD8F2"),
 "blockalipsis": ("003-blockalipsis", "cl.supergames.blockalipsis", "#B9A9FF"), "palabrasenfichas": ("004-palabras", "cl.supergames.palabrasenfichas", "#7CC8FF"),
 "quadraspace": ("005-quadra", "com.supertools.quadraspace", "#1fc7e8"), "sudokupelusa": ("006-sudoku-pelusa", "cl.supergames.sudokupelusa", "#FFA24A"),
 "enojones": ("007-enojones", "cl.supergames.enojones", "#ff4d4d"), "agujalana": ("008-aguja-lana", "cl.supergames.agujalana", "#C2356A"),
 "solitariohogar": ("009-solitario-hogar", "cl.supergames.solitariohogar", "#0F7A5A"), "mahjonghogar": ("010-mahjong-hogar", "cl.supergames.mahjonghogar", "#C2413A"),
 "anillos": ("011-anillos", "cl.supergames.anillos", "#B79BFF"), "embudoautos": ("012-embudo-autos", "cl.supergames.embudoautos", "#FFB35C"),
 "nudos": ("013-nudos", "cl.supergames.nudos", "#7FC4FF"), "cintafluye": ("014-cinta-fluye", "cl.supergames.cintafluye", "#FF9EC7"),
 "destornilla": ("015-destornilla", "cl.supergames.destornilla", "#8FE0A8"), "orugas": ("016-orugas", "cl.supergames.orugas", "#8EE07A"),
 "lucecitas": ("017-lucecitas", "cl.supergames.lucecitas", "#C9A6FF"), "gotitas": ("018-gotitas", "cl.supergames.gotitas", "#7FD4FF"),
 "mosaicos": ("019-mosaicos", "cl.supergames.mosaicos", "#FFB27A"),
}
CLAVES = "idioma todos bajar capturas datos precio gratis sin_anuncios suscripcion plataforma edad estudio mas privacidad soporte titulo_inicio bajada_inicio".split()
# ruta: idioma de la ficha de Play, columna de los titulares, textos en el orden de CLAVES
IDIOMAS = {
 "es": ("es-419", "keys", "Español|Todos los juegos|Descargar gratis en Google Play|Así se ve|Datos del juego|Precio|Gratis, con anuncios|Sin anuncios|Suscripción mensual opcional|Plataforma|Edad|Estudio|Más juegos|Privacidad|Soporte|Juegos gratis para Android: puzles, solitario y mahjong|Juegos gratis para celular hechos en Chile por SuperGames. Puzles, sudoku, solitario, mahjong y defensa de torres. Ningún nivel te obliga a pagar."),
 "en": ("en-US", "en", "English|All games|Get it free on Google Play|What it looks like|Game facts|Price|Free, with ads|No ads|Optional monthly subscription|Platform|Age|Studio|More games|Privacy|Support|Free Android games: puzzles, solitaire and mahjong|Free mobile games made in Chile by SuperGames. Puzzles, sudoku, solitaire, mahjong and tower defense. No pay-to-win."),
 "pt": ("pt-BR", "pt_BR", "Português|Todos os jogos|Baixar grátis no Google Play|Veja como é|Dados do jogo|Preço|Grátis, com anúncios|Sem anúncios|Assinatura mensal opcional|Plataforma|Idade|Estúdio|Mais jogos|Privacidade|Suporte|Jogos grátis para Android: puzzles, paciência e mahjong|Jogos grátis para celular feitos no Chile pela SuperGames. Puzzles, sudoku, paciência, mahjong e defesa de torres. Ninguém paga para ganhar."),
 "fr": ("fr-FR", "fr", "Français|Tous les jeux|Télécharger gratuitement sur Google Play|À quoi ça ressemble|Fiche du jeu|Prix|Gratuit, avec publicités|Sans publicité|Abonnement mensuel facultatif|Plateforme|Âge|Studio|Autres jeux|Confidentialité|Assistance|Jeux gratuits pour Android : puzzles, solitaire et mahjong|Jeux mobiles gratuits créés au Chili par SuperGames. Puzzles, sudoku, solitaire, mahjong et tower defense. Personne ne paie pour gagner."),
 "de": ("de-DE", "de", "Deutsch|Alle Spiele|Kostenlos bei Google Play laden|So sieht es aus|Daten zum Spiel|Preis|Kostenlos, mit Werbung|Ohne Werbung|Optionales Monatsabo|Plattform|Alter|Studio|Weitere Spiele|Datenschutz|Support|Kostenlose Android-Spiele: Puzzles, Solitär und Mahjong|Kostenlose Handyspiele von SuperGames aus Chile. Puzzles, Sudoku, Solitär, Mahjong und Tower Defense. Kein Pay-to-win."),
 "it": ("it-IT", "it", "Italiano|Tutti i giochi|Scarica gratis su Google Play|Ecco com'è|Scheda del gioco|Prezzo|Gratis, con pubblicità|Senza pubblicità|Abbonamento mensile facoltativo|Piattaforma|Età|Studio|Altri giochi|Privacy|Assistenza|Giochi gratis per Android: puzzle, solitario e mahjong|Giochi gratuiti per cellulare creati in Cile da SuperGames. Puzzle, sudoku, solitario, mahjong e tower defense. Nessuno paga per vincere."),
 "tr": ("tr-TR", "tr", "Türkçe|Tüm oyunlar|Google Play'den ücretsiz indir|Oyundan görüntüler|Oyun bilgileri|Fiyat|Ücretsiz, reklamlı|Reklamsız|İsteğe bağlı aylık abonelik|Platform|Yaş|Stüdyo|Diğer oyunlar|Gizlilik|Destek|Ücretsiz Android oyunları: bulmaca, solitaire ve mahjong|SuperGames'in Şili'de yaptığı ücretsiz mobil oyunlar. Bulmaca, sudoku, solitaire, mahjong ve kule savunması. Kazanmak için ödeme yok."),
 "ru": ("ru-RU", "ru", "Русский|Все игры|Скачать бесплатно в Google Play|Как это выглядит|Об игре|Цена|Бесплатно, с рекламой|Без рекламы|Ежемесячная подписка по желанию|Платформа|Возраст|Студия|Другие игры|Конфиденциальность|Поддержка|Бесплатные игры для Android: головоломки, пасьянс и маджонг|Бесплатные мобильные игры студии SuperGames из Чили. Головоломки, судоку, пасьянс, маджонг и защита башен. Никто не платит за победу."),
 "id": ("id", "id", "Indonesia|Semua game|Unduh gratis di Google Play|Seperti apa tampilannya|Info game|Harga|Gratis, dengan iklan|Tanpa iklan|Langganan bulanan opsional|Platform|Usia|Studio|Game lainnya|Privasi|Bantuan|Game Android gratis: puzzle, solitaire, dan mahjong|Game seluler gratis buatan SuperGames dari Chili. Puzzle, sudoku, solitaire, mahjong, dan tower defense. Tidak perlu bayar untuk menang."),
 "ja": ("ja-JP", "ja", "日本語|すべてのゲーム|Google Playで無料ダウンロード|ゲーム画面|ゲーム情報|価格|無料（広告あり）|広告なし|任意の月額サブスクリプション|対応機種|対象年齢|開発|ほかのゲーム|プライバシー|サポート|無料のAndroidゲーム：パズル、ソリティア、麻雀|チリのSuperGamesが作る無料スマホゲーム。パズル、数独、ソリティア、麻雀ソリティア、タワーディフェンス。課金しなくても勝てます。"),
 "ko": ("ko-KR", "ko", "한국어|모든 게임|Google Play에서 무료 다운로드|게임 화면|게임 정보|가격|무료, 광고 포함|광고 제거|선택형 월간 구독|플랫폼|연령|개발사|다른 게임|개인정보|지원|무료 Android 게임: 퍼즐, 솔리테어, 마작|칠레의 SuperGames가 만든 무료 모바일 게임. 퍼즐, 스도쿠, 솔리테어, 마작, 타워 디펜스. 돈을 내야 이기는 게임이 아닙니다."),
 "hi": ("hi-IN", "hi", "हिन्दी|सभी गेम|Google Play से मुफ़्त डाउनलोड करें|गेम ऐसा दिखता है|गेम की जानकारी|कीमत|मुफ़्त, विज्ञापनों के साथ|बिना विज्ञापन|वैकल्पिक मासिक सदस्यता|प्लैटफ़ॉर्म|उम्र|स्टूडियो|और गेम|निजता|सहायता|मुफ़्त Android गेम: पज़ल, सॉलिटेयर और माहजोंग|चिली के SuperGames के मुफ़्त मोबाइल गेम। पज़ल, सुडोकू, सॉलिटेयर, माहजोंग और टावर डिफ़ेंस। जीतने के लिए पैसे नहीं देने पड़ते।"),
}
UI = {k: dict(zip(CLAVES, v[2].split("|"), strict=True)) for k, v in IDIOMAS.items()}
WEB = "https://supergames.supertools.cl"
e = lambda s: html.escape(s, quote=True)
def sobre(color):
    """Texto blanco o tinta, el que más contraste con el color del juego."""
    lum = lambda h: sum(k * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4) for k, c in zip((.2126, .7152, .0722), (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))))
    con = lambda a, b: (max(a, b) + .05) / (min(a, b) + .05)
    x = max(("#ffffff", "#1A1446"), key=lambda t: con(lum(t), lum(color)))
    if con(lum(x), lum(color)) < 3: sys.exit(f"{color}: ningún texto se lee")
    if con(lum(x), lum(color)) < 4.5: print("contraste justo", color, round(con(lum(x), lum(color)), 1))
    return x
def primero(*ps):
    return next((p for p in ps if p.exists()), None) or sys.exit(f"no está {ps}")

def cargar(slug):
    carpeta, pkg, color = JUEGOS[slug]; J = R / "juegos" / carpeta
    f = json.loads(primero(J / "ficha/listings.json", J / "ficha/play/v2/ficha.json", J / "ficha/play/ficha.json").read_text())
    tit = next((p for p in (J / "ficha/titulares.csv", J / "ficha/play/titulares.csv") if p.exists()), None)
    return dict(slug=slug, pkg=pkg, f=f, tit=list(csv.DictReader(open(tit))) if tit else [], color=color,
        icono=primero(J / "entregas/ficha/icono-512.png", J / "ficha/play/icono-play-512.png", J / "ficha/icono-play-512.png"),
        dest=primero(J / "entregas/ficha/destacado-1024x500.png", J / "ficha/play/destacado.png", J / "ficha/play/grafico-destacado-1024x500.png"),
        caps=primero(J / "entregas/ficha/capturas", J / "entregas/tienda-v2/capturas", J / "entregas/tienda/capturas", J / "ficha/play/capturas"))

def imagenes(j):
    d = S / "img" / j["slug"]
    def webp(o, s, an, al):
        s.parent.mkdir(parents=True, exist_ok=True)
        if not s.exists() or s.stat().st_mtime < o.stat().st_mtime:
            subprocess.run(["cwebp", "-quiet", "-q", "80", "-resize", str(an), str(al), str(o), "-o", str(s)], check=True)
    webp(j["icono"], d / "icono.webp", 320, 320); webp(j["dest"], d / "destacado.webp", 1024, 500)
    for i in ("es-419", "en-US"):
        c = sorted(p for p in (j["caps"] / i).iterdir() if p.suffix in (".png", ".jpg")); assert len(c) == 6, (j["slug"], i, len(c))
        for n, p in enumerate(c, 1): webp(p, d / i[:2] / f"{n}.webp", 540, 960)

def cuerpo(t):
    """La descripción de Play como HTML: viñetas a lista, la línea que las encabeza a subtítulo."""
    out, lista = [], False
    ls = [x.strip() for x in t.split("\n")]
    for i, x in enumerate(ls):
        if not x or "soporte@supertools.cl" in x: continue
        v = x[0] in "•·"
        if v != lista: out.append("<ul>" if v else "</ul>"); lista = v
        if v: out.append(f"<li>{e(x[1:].strip())}</li>")
        elif i + 1 < len(ls) and ls[i + 1] and len(x) < 60 and (i == 0 or not ls[i - 1]): out.append(f"<h3>{e(x)}</h3>")
        else: out.append(f"<p>{e(x)}</p>")
    return "\n".join(out + ["</ul>"] * lista)

def resumen(t, n=158):
    t = " ".join(t.split())
    if len(t) <= n: return t
    c = max(t.rfind(p, 0, n) for p in (". ", "。", "! ", "? ", "। "))
    return t[:c + 1] if c > 60 else t[:n - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"

def pagina(l, ruta, titulo, desc, imagen, datos, cont, color):
    alt = "".join(f'<link rel="alternate" hreflang="{x}" href="{BASE}/{x}/{ruta}">\n' for x in IDIOMAS) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{ruta}">'
    otros = " ".join(f'<a href="/{x}/{ruta}" lang="{x}" hreflang="{x}"{" aria-current=page" if x == l else ""}>{UI[x]["idioma"]}</a>' for x in IDIOMAS)
    u = UI[l]; js = json.dumps({"@context": "https://schema.org", "@graph": datos}, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}/{l}/{ruta}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="SuperGames">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}/{l}/{ruta}">
<meta property="og:image" content="{BASE}{imagen}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icono.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Lexend:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/juego.css">
<style>:root{{--color-juego:{color};--sobre:{sobre(color)}}}</style>
<script type="application/ld+json">{js}</script>
</head>
<body>
{cont}
<footer>
<nav class="idiomas" aria-label="{UI['es']['idioma'] and 'Languages'}">{otros}</nav>
<a href="{WEB}/#privacidad">{u['privacidad']}</a>
<a href="mailto:soporte@supertools.cl">{u['soporte']}: soporte@supertools.cl</a>
<span>© {datetime.date.today().year} <a href="{WEB}/">SuperGames</a></span>
</footer>
</body>
</html>
"""

ORG = {"@type": "Organization", "@id": WEB + "/#org", "name": "SuperGames", "url": WEB + "/", "email": "soporte@supertools.cl", "parentOrganization": {"@type": "Organization", "name": "Supertools", "url": "https://supertools.cl"}}
def tarjeta(l, j, h):
    f = j["f"][IDIOMAS[l][0]]
    return f'<a class="tarjeta" href="/{l}/{j["slug"]}/"><img src="/img/{j["slug"]}/icono.webp" alt="" width="96" height="96" loading="lazy"><span><{h}>{e(f["title"])}</{h}>{e(f["shortDescription"])}</span></a>'

def juego(l, j, vecinos):
    loc, col, _ = IDIOMAS[l]; u = UI[l]; f = j["f"][loc]; s = j["slug"]; url = f"{BASE}/{l}/{s}/"
    play = f"https://play.google.com/store/apps/details?id={j['pkg']}"
    baja = e(f"{play}&hl={loc}&referrer=utm_source%3Dweb%26utm_medium%3Dorganic%26utm_campaign%3D{s}-{l}")
    cap = "es" if l == "es" else "en"
    nombre, _, bajo = f["title"].replace("：", ":").partition(":")
    alts = [r.get(col) or f["title"] for r in j["tit"]] if len(j["tit"]) == 6 else [f"{f['title']} {n}" for n in range(1, 7)]
    fotos = "\n".join(f'<img src="/img/{s}/{cap}/{n}.webp" alt="{e(a)}" loading="lazy" width="540" height="960">' for n, a in enumerate(alts, 1))
    filas = "".join(f"<tr><th scope=row>{u[a]}</th><td>{b}</td></tr>" for a, b in (("precio", u["gratis"]), ("sin_anuncios", u["suscripcion"]), ("plataforma", "Android"), ("edad", "13+"), ("estudio", "SuperGames (Chile)")))
    titulo = f["title"] if len(f["title"]) > 48 else f"{f['title']} | SuperGames"
    datos = [{"@type": ["VideoGame", "MobileApplication"], "@id": url + "#juego", "name": nombre.strip(), "alternateName": f["title"], "description": f["shortDescription"], "url": url, "inLanguage": l,
              "image": f"{BASE}/img/{s}/destacado.webp", "screenshot": [f"{BASE}/img/{s}/{cap}/{n}.webp" for n in range(1, 7)], "applicationCategory": "GameApplication", "operatingSystem": "Android",
              "gamePlatform": "Android", "typicalAgeRange": "13-", "installUrl": play, "sameAs": play, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": ORG["@id"]}},
             ORG, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": u["todos"], "item": f"{BASE}/{l}/"}, {"@type": "ListItem", "position": 2, "name": nombre.strip(), "item": url}]}]
    cont = f"""<header class="hero">
<div class="barra"><a class="volver" href="/{l}/">← {u['todos']}</a></div>
<div class="hero-cuerpo">
<img class="icono" src="/img/{s}/icono.webp" alt="{e(nombre.strip())}" width="160" height="160">
<div>
<h1>{e(nombre.strip())}{f' <small>{e(bajo.strip())}</small>' if bajo else ''}</h1>
<p class="bajada">{e(f['shortDescription'])}</p>
<a class="boton" href="{baja}">{u['bajar']}</a>
</div>
</div>
</header>
<main>
<section class="seccion"><h2>{u['capturas']}</h2>
<div class="capturas" tabindex="0" role="region" aria-label="{e(u['capturas'])}">
{fotos}
</div></section>
<section class="seccion texto-largo"><div class="texto">
{cuerpo(f['fullDescription'])}
</div>
<table class="ficha"><caption>{u['datos']}</caption>{filas}</table></section>
<section class="seccion"><h2>{u['mas']}</h2><div class="tarjetas">{''.join(tarjeta(l, v, 'h3') for v in vecinos)}</div></section>
</main>"""
    return pagina(l, s + "/", titulo, resumen(f["shortDescription"] + " " + f["fullDescription"].split("\n")[0]), f"/img/{s}/destacado.webp", datos, cont, j["color"])

def inicio(l, js):
    u = UI[l]; loc = IDIOMAS[l][0]
    datos = [ORG, {"@type": "WebSite", "name": "SuperGames", "url": f"{BASE}/{l}/", "inLanguage": l, "publisher": {"@id": ORG["@id"]}},
             {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n, "name": j["f"][loc]["title"], "url": f"{BASE}/{l}/{j['slug']}/"} for n, j in enumerate(js, 1)]}]
    cont = f"""<header class="hero"><div class="barra"><a class="volver" href="{WEB}/">SuperGames</a></div>
<div class="hero-cuerpo una"><div><h1 class="chico">{e(u['titulo_inicio'])}</h1><p class="bajada">{e(u['bajada_inicio'])}</p></div></div></header>
<main><section class="seccion"><div class="tarjetas">{''.join(tarjeta(l, j, 'h2') for j in js)}</div></section></main>"""
    return pagina(l, "", u["titulo_inicio"] + ("" if len(u["titulo_inicio"]) > 48 else " | SuperGames"), resumen(u["bajada_inicio"]), "/img/tidysort/destacado.webp", datos, cont, "#8FA0FF")

CSS = """
h1 small{display:block;font:700 clamp(20px,2.6vw,32px)/1.25 var(--texto);margin-top:16px;-webkit-text-stroke:0;text-shadow:none;color:var(--sobre)}
h1.chico{font-size:clamp(32px,5vw,60px)}
.hero .bajada{color:var(--sobre)}
.hero h1+.bajada{margin-top:14px}
.hero-cuerpo.una{grid-template-columns:1fr}
.hero-cuerpo>div{min-width:0;overflow-wrap:break-word}
.tarjetas{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:20px}
.tarjeta{display:flex;gap:16px;align-items:center;background:var(--blanco);border:var(--borde);border-radius:18px;padding:16px;text-decoration:none;font-size:15px;line-height:1.45}
.tarjeta:hover{box-shadow:4px 4px 0 var(--tinta)}
.tarjeta img{border-radius:22px;flex:none}
.tarjeta>span{min-width:0}
.tarjeta h2,.tarjeta h3{font:700 18px/1.25 var(--texto);margin:0 0 4px}
.texto-largo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,340px);gap:48px;align-items:start}
.ficha{border-collapse:separate;border-spacing:0;width:100%;background:var(--blanco);border:var(--borde);border-radius:18px;padding:12px 18px;font-size:16px}
.ficha caption{font-weight:700;font-size:20px;text-align:start;padding-bottom:12px}
.ficha th{text-align:start;font-weight:700;padding:8px 12px 8px 0;vertical-align:top}
.ficha td{padding:8px 0}
.idiomas{display:flex;flex-wrap:wrap;gap:4px 16px;flex-basis:100%}
.idiomas a,footer>a{display:inline-block;padding:6px 0}
.idiomas a[aria-current]{font-weight:700;text-decoration:none}
@media (max-width:800px){.texto-largo{grid-template-columns:1fr}.seccion{padding:48px 24px}}
"""

js = [cargar(s) for s in JUEGOS]
urls = []
for j in js: imagenes(j)
(S / "img/icono.webp").write_bytes((S / "img/tidysort/icono.webp").read_bytes())
(S / "juego.css").write_text((R / "comun/web/css/juego.css").read_text() + CSS)
for l in IDIOMAS:
    for ruta, h in [("", inicio(l, js))] + [(j["slug"] + "/", juego(l, j, [js[(i + k) % len(js)] for k in range(1, 7)])) for i, j in enumerate(js)]:
        p = S / l / ruta / "index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h); urls.append(ruta)
rutas = list(dict.fromkeys(urls))
x = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for r in rutas:
    al = "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{BASE}/{k}/{r}"/>' for k in IDIOMAS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/en/{r}"/>'
    x += [f"<url><loc>{BASE}/{l}/{r}</loc>{al}</url>" for l in IDIOMAS]
(S / "sitemap.xml").write_text("\n".join(x + ["</urlset>"]))
(S / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
INDEXNOW = "fd6fe37ec8069cc13c6857639f762809"  # pública: solo prueba a Bing que el sitio es nuestro
(S / f"{INDEXNOW}.txt").write_text(INDEXNOW)
(S / "404.html").write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>404 | SuperGames</title><link rel="stylesheet" href="/juego.css"><main class="seccion"><h2>404</h2><p>Esta página no existe. This page does not exist.</p><a class="boton" href="/es/">Ver los juegos</a> <a class="boton" href="/en/">See the games</a></main></html>')

# revisión: títulos únicos, largos, enlaces e imágenes que existen, JSON válido
vistos = {}; malos = []
for p in S.glob("*/**/index.html"):
    h = p.read_text(); q = str(p.relative_to(S)); t = html.unescape(re.search("<title>(.*?)</title>", h)[1]); d = html.unescape(re.search('name="description" content="(.*?)"', h)[1])
    if (q[:2], t) in vistos: malos.append(f"{q}: título repetido con {vistos[q[:2], t]}")
    vistos[q[:2], t] = q
    if len(t) > 65 or not 40 <= len(d) <= 160: malos.append(f"{q}: título {len(t)}, descripción {len(d)}")
    if h.count("<h1") != 1: malos.append(f"{q}: h1")
    json.loads(re.search(r'ld\+json">(.*?)</script>', h)[1])
    for a in re.findall(r'(?:href|src)="(/[^"]*)"', h):
        if not (S / a.lstrip("/") / ("index.html" if a.endswith("/") else "")).exists(): malos.append(f"{q}: no existe {a}")
print(len(vistos), "páginas,", len(rutas), "por idioma"); print("\n".join(malos[:40]) or "TODO BIEN"); sys.exit(bool(malos))
