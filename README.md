# Web de los juegos
- **https://juegos.supertools.cl**: la web de los juegos en 12 idiomas. La arma `sitio.py` con los textos y capturas de la ficha de Play, y la sube `publicar.sh` al VPS games-supertools (contenedor `web-juegos`, solo lectura, puerto 8080).
  - Juego nuevo: una línea en `JUEGOS` de `sitio.py` y `comun/web/publicar.sh`. Idioma nuevo: una línea en `IDIOMAS`.
  - Al cambiar una ficha en Play, actualizar también `ficha/listings.json` del juego y volver a publicar.
- **https://supergames.supertools.cl**: portada del estudio, privacidad, términos y `app-ads.txt` (sin ese archivo AdMob deja de pagar). Vive en Supertools Hosting y se publica con `update_site`, que REEMPLAZA todo: mandar `index.html` y en `files` `app-ads.txt`, `robots.txt`, `sitemap.xml` y las 8 páginas `<juego>/index.html` de esta carpeta, que redirigen a la web nueva.
- `supertools/*.html`: las redirecciones de los 10 sitios sueltos (`tidysort.supertools.cl`, etc.).
