# app/config/base.py
import os
from urllib.parse import quote_plus

def build_db_uri():
    """Build database URI from environment variables."""
    # Opción 1: Usar DATABASE_URL directa (preferida en despliegues como Heroku)
    url = os.getenv("DATABASE_URL")
    if url:
        # Si existe DATABASE_URL, verificar que tenga sslmode=require para seguridad
        return url if "sslmode=" in url else (url + ("&" if "?" in url else "?") + "sslmode=require")
    
    # Opción 2: Construir URI desde variables individuales de Supabase
    user = os.getenv("SUPABASE_DB_USER", "postgres")
    pwd = quote_plus(os.getenv("SUPABASE_DB_PASSWORD", ""))  # quote_plus codifica caracteres especiales
    host = os.getenv("SUPABASE_DB_HOST", "localhost")
    port = os.getenv("SUPABASE_DB_PORT", "5432")
    name = os.getenv("SUPABASE_DB_NAME", "postgres")
    
    # Construye la URI completa con SSL obligatorio
    return f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{name}?sslmode=require"

# Flask nos permite definir configuraciones mediante clases. 
# En este caso, usamos una clase base y luego podemos extenderla para
# diferentes entornos (desarrollo, producción, testing, etc.).

class Config:
    """Base configuration class."""
    # Clave secreta para firmar cookies y tokens CSRF
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me")
    
    # URI de conexión a la base de datos
    SQLALCHEMY_DATABASE_URI = build_db_uri()
    
    # Desactiva el tracking de modificaciones (ahorra memoria)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuraciones del engine de SQLAlchemy para optimizar conexiones
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,        # Verifica conexiones antes de usarlas
        "pool_recycle": 300,          # Recicla conexiones cada 5 minutos
        "connect_args": {"sslmode": "require"},  # Fuerza SSL en todas las conexiones
    }
