# app/core/extensions.py
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# Inicialización de extensiones sin app (patrón de fábrica)
db = SQLAlchemy()           # ORM para manejo de base de datos
migrate = Migrate()         # Sistema de migraciones de esquema
login_manager = LoginManager()  # Manejo de sesiones de usuario
bcrypt = Bcrypt()          # Hash seguro de contraseñas


# Para poder usar las extensiones, debemos inicializarlas con la app. 
# Esto se hace en una función aparte para mantener el código limpio.
def init_extensions(app):
    """Initialize Flask extensions with the app instance."""
    # Vincula todas las extensiones con la instancia de Flask
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Para que el login manager funcione correctamente, necesitamos
    # definir algunas configuraciones y funciones adicionales.

    # Establece la ruta por defecto a la que se redirige cuando un usuario no autenticado intenta acceder a una página protegida.
    # Aquí, 'auth.login' es el endpoint del blueprint de autenticación donde se maneja el login. Donde 'auth' es el nombre del blueprint y 'login' es la función de vista.
    login_manager.login_view = 'auth.login'

    # Esta función se utiliza por Flask-Login para cargar un usuario desde la base de datos usando su ID.
    # El decorador @login_manager.user_loader indica que esta función será llamada automáticamente por Flask-Login.
    # Se importa el modelo User y se busca el usuario por su ID usando la consulta User.query.get(int(user_id)).
    # Si el usuario existe, se retorna el objeto User; si no, retorna None.
    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User
        return User.query.get(int(user_id))
