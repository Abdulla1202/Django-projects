#!/usr/bin/env bash
# Start script — runs migrations then starts the server
# Migrations run here because DB is only accessible at runtime on Render
set -o errexit

echo "Running migrations..."
python manage.py migrate --no-input

echo "Starting server..."
gunicorn todo.wsgi --log-file -
