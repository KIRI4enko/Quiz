from .settings import *
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}}
CHANNEL_LAYERS = {'default': {'BACKEND': 'channels.layers.InMemoryChannelLayer'}}
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
DEBUG = True
INSTALLED_APPS = ['daphne', *INSTALLED_APPS]
