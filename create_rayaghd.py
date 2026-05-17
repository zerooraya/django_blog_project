"""
Run this once to create the Rayaghd superuser account:
    python create_rayaghd.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from django.contrib.auth.models import User

username = 'Rayaghd'
password = 'rayaghd123'
email = 'rayaghd@example.com'

if User.objects.filter(username=username).exists():
    print(f'User {username} already exists!')
else:
    user = User.objects.create_superuser(username=username, email=email, password=password)
    print(f'Created superuser: {username}')
    print(f'Password: {password}')
    print(f'Go to: http://127.0.0.1:8000/login/')
