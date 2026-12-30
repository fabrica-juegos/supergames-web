#!/usr/bin/env python3
"""Hace la página de juegos nuevos dentro de la web, con el molde de nudos/ y los textos de su ficha de Play.
Uso (desde fabrica/): python3 comun/web/paginas.py NNN-slug:#COLOR ...   Después: tarjeta en index.html, lista del script, README y publicar."""
import csv, html, json, pathlib, re, subprocess, sys
W = pathlib.Path(__file__).parent
CDN = "https://cdn.jsdelivr.net/gh/fabrica-juegos/supergames-web@main/"
molde = (W / "nudos/index.html").read_text()
for a in sys.argv[1:]:
    carpeta, color = a.split(":"); slug = carpeta.split("-", 1)[1]
    J = W.parent.parent / "juegos" / carpeta
    f = json.loads((J / "ficha/listings.json").read_text())["es-419"]
    nombre = f["title"].split(":")[0]
    img = W / slug / "img"; img.mkdir(parents=True, exist_ok=True)
    F = J / "entregas/ficha"
    def webp(o, d, *t): subprocess.run(["cwebp", "-quiet", "-q", "80", "-resize", *t, str(o), "-o", str(img / d)], check=True)
    webp(F / "icono-512.png", "icono.webp", "320", "320"); webp(F / "destacado-1024x500.png", "destacado.webp", "1024", "500")
    alts = [r["es_ES"] for r in csv.DictReader(open(J / "ficha/titulares.csv"))]
    caps = sorted((F / "capturas/es-419").glob("*.jpg")); assert len(caps) == len(alts) == 6
    e = lambda s: html.escape(s, quote=True)
    cap = ""
    for i, (c, t) in enumerate(zip(caps, alts), 1):
        webp(c, f"captura-{i}.webp", "540", "960")
        cap += f'      <img src="{CDN}{slug}/img/captura-{i}.webp" alt="{e(t)}" loading="lazy" width="540" height="960">\n'
    intro, juega, trae, cierre, _ = f["fullDescription"].split("\n\n")
    li = lambda b: "".join(f"        <li>{e(x[2:])}</li>\n" for x in b.split("\n")[1:])
    p = molde.replace("/nudos/", f"/{slug}/").replace("id=cl.supergames.nudos", f"id=cl.supergames.{slug}").replace("Nudos", nombre).replace("#7FC4FF", color)
    viejo = re.search(r'name="description" content="([^"]*)"', molde)[1]
    p = p.replace(viejo, e(intro))
    pon = lambda patron, nuevo, p: re.subn(patron, lambda m: m[1] + nuevo + m[2], p, count=1, flags=re.S)
    for patron, nuevo in ((r'(aria-label="Capturas del juego">\n).*?(    </div>)', cap), (r"(Cómo se juega</h3>\n      <ul>\n).*?(      </ul>)", li(juega)),
                          (r"(Qué trae</h3>\n      <ul>\n).*?(      </ul>)", li(trae)), (r"(</ul>\n      <p>)Funciona.*?(</p>)", e(cierre))):
        p, n = pon(patron, nuevo, p); assert n == 1, patron
    assert not re.search("nudos|soga", p, re.I)
    (W / slug / "index.html").write_text(p); print(slug, len(p))
