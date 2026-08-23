#!/usr/bin/env bash
# Start script — runs migrations, creates superuser, then starts the server
set -o errexit

echo "Running migrations..."
python manage.py migrate --no-input

echo "Creating superuser (if not exists)..."
python create_superuser.py

echo "Starting server..."
gunicorn todo.wsgi --log-file -
