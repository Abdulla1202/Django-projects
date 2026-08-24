"""
Auto-create superuser from environment variables.
Run this script with: python create_superuser.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo.settings')
django.setup()

from django.contrib.auth.models import User

username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@taskflow.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

# Only create superuser if both username and password are provided via env vars
if username and password:
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username=username, email=email, password=password)
        print(f'Superuser "{username}" created successfully!')
    else:
        print(f'Superuser "{username}" already exists, skipping.')
else:
    print('DJANGO_SUPERUSER_USERNAME or DJANGO_SUPERUSER_PASSWORD not set, skipping superuser creation.')
