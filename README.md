# supergames-web
Web del estudio SuperGames: https://supergames.supertools.cl
Deploy via Supertools (deploy_github). index.html es la web; app-ads.txt es la linea de AdMob.

El sitio `supergames` en vivo se publica con update_site y REEMPLAZA todo: mandar siempre en `files` app-ads.txt, robots.txt, css/juego.css y `<juego>/index.html` de embudoautos, nudos, cintafluye, destornilla, orugas, lucecitas, gotitas y mosaicos (los de esta carpeta), o se borran.

Esos ocho juegos viven dentro de la web principal porque la cuenta tiene 20 sitios. Sus imágenes (`<juego>/img/`) se sirven desde la rama main por cdn.jsdelivr.net: update_site solo acepta texto.

`index.html` es la portada en vivo. `supertools/supergames-portada.html` es un enlace a ese mismo archivo: se edita uno solo.

El hosting no abre `/juego/` (muestra la portada): se enlaza a `/juego/index.html`, y un script al inicio de la portada redirige la dirección corta.

Página de un juego nuevo: `python3 comun/web/paginas.py NNN-slug:#COLOR` (molde: nudos).
