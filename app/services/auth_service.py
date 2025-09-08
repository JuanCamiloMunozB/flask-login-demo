# app/services/auth_service.py
from app.models.user import User
from app.core.extensions import db
from app.core.exceptions import AuthenticationError
 
class AuthService:
    """Service for user authentication operations."""
    
    # La función register_user verifica si el nombre de usuario ya existe en la base de datos, 
    # y si no existe, crea un nuevo usuario con la contraseña hasheada para mayor seguridad. 
    @staticmethod
    def register_user(username: str, password: str) -> User:
        """Register a new user."""
        # Verifica si el usuario ya existe en la base de datos
        # SQLAlchemy nos permite hacer consultas de manera sencilla usando el modelo User, sin la necesidad de escribir SQL directamente.
        # En este caso, usamos filter_by para buscar un usuario con el mismo nombre.
        if User.query.filter_by(username=username).first():
            raise AuthenticationError("Username already exists")
        
        # Crea un nuevo usuario con contraseña hasheada
        user = User(username=username)
        user.set_password(password)  # Aqui llamamos al método del modelo User que genera el hash seguro
        
        # Guarda el usuario en la base de datos
        db.session.add(user)
        db.session.commit()
        return user
    
    # La función authenticate_user busca el usuario por nombre de usuario y valida la contraseña 
    # utilizando el método seguro definido en el modelo de usuario. Si las credenciales no son válidas, 
    # lanza una excepción personalizada de autenticación.
    @staticmethod
    def authenticate_user(username: str, password: str) -> User:
        """Authenticate a user with username and password."""
        # Busca el usuario por nombre de usuario
        user = User.query.filter_by(username=username).first()
        
        # Verifica que existe y que la contraseña es correcta
        if user and user.check_password(password):
            return user
        
        # Si no existe o contraseña incorrecta, lanza excepción
        raise AuthenticationError("Invalid credentials")
