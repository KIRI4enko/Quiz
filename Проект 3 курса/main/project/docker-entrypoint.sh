#!/bin/sh
set -eu
mkdir -p /data/media
if [ ! -f /data/.initialized ]; then
  if [ -f /app/db.sqlite3 ]; then cp /app/db.sqlite3 /data/db.sqlite3; fi
  if [ -d /app/media ]; then cp -a /app/media/. /data/media/; fi
  touch /data/.initialized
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
