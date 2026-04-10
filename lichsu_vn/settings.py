"""
Django settings for lichsu_vn project.
"""

from pathlib import Path
import os
import dj_database_url  # Cần cài: pip install dj-database-url

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# ==============================================
#  CẤU HÌNH BẢO MẬT & DEBUG
# ==============================================
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-wxm)v#oc(&vyx6s8_d^5#du+$5wj3!gqu@$=t!qs_+mj66)y(-')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['*']  # Khi deploy thay bằng domain thật

# ==============================================
#  ĐỊNH NGHĨA ỨNG DỤNG
# ==============================================
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Third-party apps
    'crispy_forms',
    'crispy_bootstrap5',
    # Local apps
    'history',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',   # Phục vụ static files hiệu quả
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'lichsu_vn.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # Có thể thêm thư mục templates chung ở đây nếu cần
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'lichsu_vn.wsgi.application'

# ==============================================
#  CƠ SỞ DỮ LIỆU
# ==============================================
# Mặc định dùng SQLite cho development, tự động chuyển PostgreSQL khi có DATABASE_URL
DATABASES = {
    'default': dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600
    )
}

# ==============================================
#  XÁC THỰC MẬT KHẨU
# ==============================================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ==============================================
#  QUỐC TẾ HÓA
# ==============================================
LANGUAGE_CODE = 'vi'
TIME_ZONE = 'Asia/Ho_Chi_Minh'
USE_I18N = True
USE_TZ = True

# ==============================================
#  STATIC & MEDIA FILES
# ==============================================
STATIC_URL = '/static/'

# Nơi Django tìm static files trong quá trình development
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'history/static'),   # Thư mục static của app history
    # Bạn có thể thêm thư mục static chung nếu muốn
]

# Nơi tập trung tất cả static files khi chạy collectstatic (production)
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Sử dụng WhiteNoise để nén và phục vụ static files hiệu quả
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files (file upload bởi người dùng)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# ==============================================
#  CRISPY FORMS (Bootstrap 5)
# ==============================================
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# ==============================================
#  CẤU HÌNH MẶC ĐỊNH CHO PRIMARY KEY
# ==============================================
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ==============================================
#  BẢO MẬT KHI DEPLOY (Production)
# ==============================================
if not DEBUG:
    # Bật HTTPS
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # Cho phép host cụ thể (khi deploy sẽ thêm domain Render)
    # ALLOWED_HOSTS = ['your-app.onrender.com', 'www.your-domain.com']