#!/usr/bin/env bash

set -Eeuo pipefail

echo "Waiting for postgres at ${DB_HOST}:${DB_PORT}..."
while ! nc -z -w 1 "$DB_HOST" "$DB_PORT"; do
	echo " ...PostgreSQL still unavailable - sleeping..."
	sleep 0.1
done
echo "PostgreSQL started"

uv run manage.py collectstatic --no-input
uv run manage.py migrate --no-input

DJANGO_SUPERUSER_PASSWORD=123123 \
	DJANGO_SUPERUSER_EMAIL=admin@test.test \
	uv run manage.py createsuperuser --name="Super User" --noinput || true

if [ "$#" -gt 0 ]; then
	exec "$@"
else
	echo "Starting application..."
	exec uv run gunicorn profiles.wsgi:application \
		--bind 0.0.0.0:8000 \
		--workers 3 \
		--threads 2 \
		--access-logfile - \
		--error-logfile - \
		--capture-output
fi
