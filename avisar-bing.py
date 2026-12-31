#!/usr/bin/env python3
"""Avisa a Bing (y a los que usan IndexNow) qué páginas hay en juegos.supertools.cl. Correr después de publicar.sh."""
import json, pathlib, re, urllib.error, urllib.request as r
k = re.search(r'INDEXNOW = "(\w+)"', (pathlib.Path(__file__).parent / "sitio.py").read_text())[1]
H = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json; charset=utf-8"}
u = re.findall("<loc>(.*?)</loc>", r.urlopen(r.Request("https://juegos.supertools.cl/sitemap.xml", headers=H)).read().decode())
try:
    print("Bing recibió", len(u), "páginas:", r.urlopen(r.Request("https://api.indexnow.org/indexnow", json.dumps({"host": "juegos.supertools.cl", "key": k, "keyLocation": f"https://juegos.supertools.cl/{k}.txt", "urlList": u}).encode(), H)).status)
except urllib.error.HTTPError as e:
    raise SystemExit(f"Bing respondió {e.code}: {e.read()[:200].decode()}")
