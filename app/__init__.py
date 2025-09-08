# app/__init__.py
from flask import Flask, redirect, url_for
from flask_login import current_user
from app.core.extensions import init_extensions
from app.blueprints.auth import auth

# Colocamos esta factory en __init__.py porque en Python ese archivo marca el directorio
# como paquete y suele usarse como punto de entrada del paquete. Exportar create_app
# desde app.__init__ permite hacer "from app import create_app" y mantiene la inicialización
# y el registro de componentes (extensiones, blueprints, rutas) en un único lugar.

def create_app(config_object=None):
    # Crear y configurar la aplicación Flask (Application Factory)
    # - Patrón recomendado en Flask: una función que crea y devuelve la app.
    # - Permite crear varias instancias con distinta configuración (tests, dev, prod).
    # - Evita importaciones circulares porque la app se crea bajo demanda.
    app = Flask(__name__)
    
    # Cargar la configuración correcta
    # - Si no se pasa explicitamente un objeto de configuración, se obtiene según entorno.
    # - app.config.from_object carga solo atributos en MAYÚSCULAS de la clase/ módulo.
    #   Esto convierte constantes de configuración en valores usados por Flask y extensiones.
    if config_object is None:
        from config import get_config
        config_object = get_config()
    app.config.from_object(config_object)
    
    # Inicializar extensiones con la app (db, migrate, login_manager, bcrypt, ...)
    init_extensions(app)
    
    # Registrar blueprints (módulos de rutas)
    # - Los blueprints agrupan rutas y recursos (p. ej. auth) y permiten prefijos de URL y
    #   reutilización/registro múltiple si fuera necesario.
    # - Registrar en el factory centraliza la estructura de la app al iniciarse.
    app.register_blueprint(auth, url_prefix="/auth")
    
    # Ruta raíz: comportamiento según estado de autenticación
    # - current_user es un proxy de Flask-Login que solo funciona dentro del contexto de petición.
    # - Si el usuario está autenticado, redirigimos a su dashboard; si no, redirigimos al login.
    # - url_for genera la URL del endpoint 'auth.login' (requiere contexto; aquí se invoca durante la petición).
    @app.route('/')
    def root():
        # Si el usuario está autenticado, mostrar bienvenida
        if current_user.is_authenticated:
            return redirect(url_for('auth.dashboard'))
        # Si no está autenticado, redirigir al endpoint de login del blueprint 'auth'
        return redirect(url_for('auth.login'))
    
    return app
