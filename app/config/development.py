# app/config/development.py
from .base import Config

class DevelopmentConfig(Config):
    """Development configuration."""
    # Activa el modo debug para recarga automática y mejor debugging
    DEBUG = True
