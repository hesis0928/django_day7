from pathlib import Path

# ─────────────────────────────────────────────────────────────
# 1) 베이스 디렉터리
# ─────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────────────────────
# 2) 보안 설정
# ─────────────────────────────────────────────────────────────
SECRET_KEY = 'your-secret-key-here'
DEBUG = True
ALLOWED_HOSTS = []


# ─────────────────────────────────────────────────────────────
# 3) 앱 등록
# ─────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    # Django 기본 앱
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # 서드파티 앱
    'django_summernote',
    'django_cleanup.apps.CleanupConfig',

    # 프로젝트 앱
    'todo',
    'users',

    # 내 앱
    'users.apps.UsersConfig',
    'todo.apps.TodoConfig',
]


# ─────────────────────────────────────────────────────────────
# 4) 미들웨어
# ─────────────────────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ─────────────────────────────────────────────────────────────
# 5) URL 설정
# ─────────────────────────────────────────────────────────────
ROOT_URLCONF = 'config.urls'


# ─────────────────────────────────────────────────────────────
# 6) 템플릿 설정
# ─────────────────────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # 프로젝트 루트의 templates/ 폴더를 참조하도록 수정
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',  # 로그인 URL next 파라미터 사용
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ─────────────────────────────────────────────────────────────
# 7) WSGI & ASGI (둘 중 하나만 필요하면 다른 쪽은 주석 처리)
# ─────────────────────────────────────────────────────────────
WSGI_APPLICATION = 'config.wsgi.application'
ASGI_APPLICATION = 'config.asgi.application'


# ─────────────────────────────────────────────────────────────
# 8) 데이터베이스
# ─────────────────────────────────────────────────────────────
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ─────────────────────────────────────────────────────────────
# 9) 비밀번호 검증
# ─────────────────────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]


# ─────────────────────────────────────────────────────────────
# 10) 국제화
# ─────────────────────────────────────────────────────────────
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Seoul'
USE_I18N = True
USE_TZ = True


# ─────────────────────────────────────────────────────────────
# 11) 정적 파일 (CSS, JS, 이미지)
# ─────────────────────────────────────────────────────────────
# static / media 설정
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

STATIC_URL = '/static/'

# 개발 중에는 아래 폴더를 탐색
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
# 배포 시 collectstatic으로 모을 경로
STATIC_ROOT = BASE_DIR / 'staticfiles'


# ─────────────────────────────────────────────────────────────
# 12) 미디어 파일 (사용자가 업로드하는 파일)
# ─────────────────────────────────────────────────────────────
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


# ─────────────────────────────────────────────────────────────
# 13) 로그인/로그아웃 리다이렉트 URL
# ─────────────────────────────────────────────────────────────
LOGIN_URL = 'users:login'
# 로그인 성공 후 CBV To-Do 리스트로 이동
LOGIN_REDIRECT_URL = 'cbv:cbv_todo_list'
# 로그아웃 후 로그인 페이지로 이동
LOGOUT_REDIRECT_URL = 'users:login'


# ─────────────────────────────────────────────────────────────
# 14) 나머지 설정 (기본값 유지)
# ─────────────────────────────────────────────────────────────
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Summernote 설정
SUMMERNOTE_CONFIG = {
    'disable_resize_editor': True,
    'attachment_require_authentication': True,
    'summernote': {
        'width': '100%',
        'height': '480',
        'toolbar': [
            ['style', ['bold', 'italic', 'underline', 'clear']],
            ['para', ['ul', 'ol', 'paragraph']],
            ['insert', ['link', 'picture', 'video']],
            ['view', ['fullscreen', 'codeview']],
        ],
        'dialogsInBody': True,
    },
}
