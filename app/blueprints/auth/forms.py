# app/blueprints/auth/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from app.models.user import User

# Formulario de registro y login usando Flask-WTF y WTForms.
# Estas librerias nos permite crear formularios web con clases de Python, sin necesidad de escribir HTML manualmente.
# - WTForms: biblioteca independiente que define campos, validadores y lógica de formularios en Python (Field, StringField, PasswordField, validators, etc.). No depende de Flask.
# - Flask-WTF: extensión para Flask que integra WTForms con la app Flask. Añade CSRF automático, helpers como FlaskForm, validate_on_submit(), soporte para reCAPTCHA y configuración vía app.config, y simplifica obtener datos de request/form.
# - En práctica: usas WTForms para los campos/validators y Flask-WTF para integrarlo en Flask.
class RegisterForm(FlaskForm):
    """User registration form."""
    # Campo de nombre de usuario con validaciones
    username = StringField('Username', validators=[
        DataRequired(),        # Campo obligatorio
        Length(3, 80)         # Entre 3 y 80 caracteres
    ])
    
    # Campo de contraseña con validaciones
    password = PasswordField('Password', validators=[
        DataRequired(),        # Campo obligatorio
        Length(6, 128)        # Entre 6 y 128 caracteres
    ])
    
    # Campo de confirmación de contraseña
    confirm = PasswordField('Confirm Password', validators=[
        DataRequired(),        # Campo obligatorio
        EqualTo('password')   # Debe ser igual al campo 'password'
    ])
    
    # Botón de envío
    submit = SubmitField('Register')

    # Esta función es un validador personalizado para WTForms y se ejecuta automáticamente cuando existe
    # un método con el nombre validate_<fieldname> (aquí validate_username) durante la llamada a
    # form.validate(). No es necesario llamarla explícitamente.
    def validate_username(self, username):
        """Validate that username is unique."""
        # verifica que el username no exista
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already in use')

class LoginForm(FlaskForm):
    """User login form."""
    # Campos básicos para login
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')
