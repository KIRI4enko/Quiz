import os
import secrets

import django

django.setup()

from django.contrib.auth.models import User

if not User.objects.filter(is_superuser=True).exists():
    username = os.environ.get("QUIZ_ADMIN_USERNAME", "admin")
    password = os.environ.get("QUIZ_ADMIN_PASSWORD") or secrets.token_urlsafe(16)
    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()
    else:
        User.objects.create_superuser(username, password=password)
    print(f"Администратор создан. Логин: {username} Пароль: {password}", flush=True)
