#!/bin/bash
# Arma la web de los juegos y la sube al VPS games-supertools. Uso: comun/web/publicar.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 comun/web/sitio.py
V="ssh -o BatchMode=yes -o ProxyCommand='cloudflared access ssh --hostname games-supertools-ssh.supertools.cl'"
D=root@games-supertools-ssh.supertools.cl
export COPYFILE_DISABLE=1
tar --no-xattrs -czf - -C .trabajo sitio-juegos -C "$PWD/comun/web" nginx.conf | eval "$V $D" "'
set -e; mkdir -p /srv/web-juegos; cd /srv/web-juegos; rm -rf nuevo; mkdir nuevo; tar --no-same-owner -xzf - -C nuevo
mkdir -p sitio; rsync -a --delete --chmod=D755,F644 nuevo/sitio-juegos/ sitio/; install -m 644 nuevo/nginx.conf nginx.conf; rm -rf nuevo
if docker inspect web-juegos >/dev/null 2>&1; then docker exec web-juegos nginx -t -q && docker restart web-juegos >/dev/null
else docker run -d --name web-juegos --restart unless-stopped --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges --memory 48m --pids-limit 32 -p 8080:8080 -v /srv/web-juegos/sitio:/sitio:ro -v /srv/web-juegos/nginx.conf:/etc/nginx/conf.d/default.conf:ro nginxinc/nginx-unprivileged:alpine >/dev/null; fi
sleep 2; curl -s -o /dev/null -w \"dentro del servidor: %{http_code}\\n\" localhost:8080/es/nudos/'"
