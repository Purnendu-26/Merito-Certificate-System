import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
UPLOAD_ROOT = STATIC_DIR / "uploads"

load_dotenv()


class Config:
    """Centralised configuration for the Merito application."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/merito")
    ADMIN_SPECIAL_KEY = os.getenv("ADMIN_SPECIAL_KEY", "MERITO-ADMIN-2025")

    # File upload handling
    UPLOAD_FOLDER = UPLOAD_ROOT
    TEMPLATE_UPLOAD_FOLDER = UPLOAD_ROOT / "templates"
    EXCEL_UPLOAD_FOLDER = UPLOAD_ROOT / "excels"
    CERTIFICATE_OUTPUT_FOLDER = UPLOAD_ROOT / "generated"
    QR_FOLDER = UPLOAD_ROOT / "qr"
    PREVIEW_FOLDER = UPLOAD_ROOT / "previews"
    EVENT_POSTER_FOLDER = UPLOAD_ROOT / "event_posters"

    MAX_CONTENT_LENGTH = 32 * 1024 * 1024  # 32MB
    ALLOWED_TEMPLATE_EXTENSIONS = {"png", "jpg", "jpeg"}
    ALLOWED_DATA_EXTENSIONS = {"xlsx", "xls", "csv"}
    ALLOWED_POSTER_EXTENSIONS = {"png", "jpg", "jpeg"}
    
    # Gemini API
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    
    # Email Configuration
    MAIL_SERVER = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
    MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "True") == "True"
    MAIL_USE_SSL = os.getenv("MAIL_USE_SSL", "False") == "True"
    MAIL_USERNAME = os.getenv("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD", "")
    MAIL_DEFAULT_SENDER = os.getenv("MAIL_DEFAULT_SENDER", "")

    # Font handling
    FONT_FOLDER = STATIC_DIR / "fonts"
    DEFAULT_FONTS = [
        {"name": "DejaVu Sans", "file": "DejaVuSans.ttf"},
        {"name": "DejaVu Sans Bold", "file": "DejaVuSans-Bold.ttf"},
        {"name": "DejaVu Serif", "file": "DejaVuSerif.ttf"},
        {"name": "DejaVu Serif Bold", "file": "DejaVuSerif-Bold.ttf"},
        {"name": "DejaVu Sans Mono", "file": "DejaVuSansMono.ttf"},
    ]

    # Certificate defaults
    CERTIFICATE_NUMBER_PREFIX = os.getenv("CERTIFICATE_NUMBER_PREFIX", "001")


