#!/usr/bin/env bash
# Build script for Render deployment
# NOTE: Database is NOT accessible during build phase on Render,
# so migrations are run at startup instead (see start.sh)
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
