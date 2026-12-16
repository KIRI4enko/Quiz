#!/bin/sh
set -eu
mkdir -p /data/media
seed_version="${QUIZ_SEED_VERSION:-initial}"
current_version="$(cat /data/seed_version 2>/dev/null || true)"
if [ -f /app/db.sqlite3 ] && [ "$current_version" != "$seed_version" ]; then
  if [ -f /data/db.sqlite3 ]; then
    cp /data/db.sqlite3 "/data/db.before-seed-$(date +%Y%m%d-%H%M%S).sqlite3"
  fi
  cp /app/db.sqlite3 /data/db.sqlite3
  if [ -d /app/media ]; then cp -a /app/media/. /data/media/; fi
  printf '%s\n' "$seed_version" > /data/seed_version
  echo "Начальная база $seed_version загружена."
fi
if [ ! -f /data/secret_key ]; then
  python -c 'import secrets; print(secrets.token_urlsafe(48))' > /data/secret_key
  chmod 600 /data/secret_key
fi
export SECRET_KEY="$(cat /data/secret_key)"
python manage.py migrate --noinput
python manage.py collectstatic --noinput
python docker_bootstrap.py
printf '\nВикторина запущена: http://127.0.0.1:8000/\n'
exec daphne -b 0.0.0.0 -p 8000 project.asgi:application
