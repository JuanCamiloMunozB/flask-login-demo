# app/models/user.py
from flask_login import UserMixin
from app.core.extensions import db, bcrypt

# La clase User representa a un usuario en la base de datos para autenticación.
# Hereda de UserMixin (para integración con Flask-Login) y db.Model (para ORM de SQLAlchemy).
# UserMixin proporciona métodos y propiedades estándar (como is_authenticated, is_active, get_id) 
# necesarios para la gestión de sesiones y autenticación de usuarios en Flask-Login.
# db.Model permite mapear la clase User a una tabla de la base de datos usando SQLAlchemy, 
# facilitando operaciones CRUD y la persistencia de datos de usuario.
class User(UserMixin, db.Model):
    """User model for authentication."""
    # Nombre específico de tabla para evitar conflictos con 'users' reservado
    __tablename__ = 'app_users'
    
    # Campos de la tabla (Columnas)
    # SQLAlchemy nos permite definir las columnas de la tabla como atributos de la clase y especificar sus tipos y restricciones.
    # En este caso, tenemos:
    
    # El campo id es una columna de tipo entero, actúa como clave primaria y se autoincrementa automáticamente.
    id = db.Column(db.Integer, primary_key=True)

    # El campo username es una columna de tipo cadena (String) con una longitud máxima de 80 caracteres, debe ser único (unique) y no puede ser nulo (nullable=False).
    # Esto es porque el nombre de usuario es el identificador principal para login, lo que implica que no puede haber dos usuarios con el mismo nombre o que esté vacío.
    username = db.Column(db.String(80), unique=True, nullable=False)

    # El campo password_hash es una columna de tipo cadena (String) con una longitud máxima de 128 caracteres, no puede ser nulo.
    # Aquí almacenamos el hash seguro de la contraseña, nunca la contraseña en texto plano, lo que es crucial para la seguridad.
    password_hash = db.Column(db.String(128), nullable=False)

    # El método set_password genera un hash seguro de la contraseña usando bcrypt,
    # nunca almacena la contraseña en texto plano, lo que protege contra robos de datos.
    def set_password(self, password: str):
        """Set the user's password hash."""
        # Genera hash seguro de la contraseña usando bcrypt
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    # El método check_password verifica si una contraseña dada coincide con el hash almacenado,
    # permitiendo autenticación segura sin exponer la contraseña original.
    def check_password(self, password: str) -> bool:
        """Check if the provided password matches the user's password hash."""
        # Verifica si la contraseña coincide con el hash almacenado
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        """String representation of the user object."""
        return f"<User {self.username}>"
