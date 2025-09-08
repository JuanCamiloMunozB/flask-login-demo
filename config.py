# config.py
import os
from app.config.base import Config as BaseConfig
from app.config.development import DevelopmentConfig

# Con esta configuración, puedes fácilmente cambiar entre diferentes entornos simplemente
# modificando la variable de entorno FLASK_ENV. Por defecto, se usará la configuración
# de desarrollo si no se especifica otra.

# En esta guia, trabajaremos con DevelopmentConfig.

# from app.config.production import ProductionConfig
# from app.config.testing import TestingConfig

Config = BaseConfig

config = {
    'development': DevelopmentConfig,
    'default': Config
    # 'production': ProductionConfig,
    # 'testing': TestingConfig,
}

def get_config():
    """Get configuration based on environment."""
    env = os.getenv('FLASK_ENV', 'default') # Se usa 'default' si no se define FLASK_ENV
    return config.get(env, Config)
    
