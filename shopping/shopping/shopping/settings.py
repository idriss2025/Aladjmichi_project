from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-&m)lg+zz@n2%uyc_kkxv7bog9q7$f!jp^fyz#onf9w4bt#!p6c'

DEBUG = True
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

ALLOWED_HOSTS = []

MEDIA_URL='/media/'
MEDIA_ROOT= os . path . join (BASE_DIR, 'media')


INSTALLED_APPS = [
    'category',
    'accounts',
    'shop',
    'shopping',
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'shopping.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.request',
            ],
        },
    },
]

WSGI_APPLICATION = 'shopping.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': str(BASE_DIR / 'db.sqlite3'),

    }
}
JAZZMIN_SETTINGS = {
    "site_title": "Mağazam Admin",
    "site_header": "Mağazam",
    "site_brand": "Mağazam Yönetim",
    "welcome_sign": "Mağazam Yönetim Paneline Hoşgeldiniz",
    "copyright": "Mağazam Ltd 2026",
    "search_model": ["category.Category", "category.SubCategory"],
    "user_avatar": None,
    
    # --- ترتيب القائمة الجانبية (هنا السر!) ---
    "topmenu_links": [
        {"name": "Ana Sayfa", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"model": "category.Category"},
        {"model": "category.SubCategory"},
    ],

    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    # --- إضافة أيقونات للأقسام لتبدو احترافية ---
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        "category.Category": "fas fa-list",  # أيقونة قائمة للأقسام
        "category.SubCategory": "fas fa-box-open",  # أيقونة صندوق للمنتجات الفرعية
    },
    
    "order_with_respect_to": ["category", "shop", "accounts"],
}
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'shop/static'),
]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'