# app/blueprints/auth/routes.py
from flask import request, render_template, redirect, url_for, flash
from flask_login import current_user, login_user, logout_user, login_required
from . import auth
from .forms import RegisterForm, LoginForm
from app.services.auth_service import AuthService
from app.core.exceptions import AuthenticationError

# Este archivo define las rutas del blueprint "auth".
# En Flask los blueprints agrupan funcionalidad relacionada (aquí: autenticación)
# y se registran en la app principal desde la fábrica de aplicaciones.
# Esto ayuda a organizar el código y facilita pruebas e importaciones.

# Se importan los formularios WTForms (RegisterForm, LoginForm). WTForms
# proporciona validación y, si está configurado, protección CSRF.
# En las vistas se usa form.validate_on_submit() que combina comprobar
# que la petición es POST y que los validadores pasan correctamente.

# La lógica de negocio de autenticación se delega a AuthService.
# Las vistas actúan como controladores ligeros: validan entrada, orquestan
# llamadas al servicio y retornan respuestas HTTP (templates / redirects).
# Esto sigue el principio de separación de responsabilidades.

# Uso de flash(): Flask almacena mensajes en la sesión para mostrarlos
# en la siguiente renderización. Es útil para feedback tras un redirect.

@auth.route('/register', methods=['GET', 'POST'])
def register():
    """Handle user registration."""
    form = RegisterForm()
    
    # GET: mostrar formulario vacío.
    # POST: procesar datos enviados. validate_on_submit() maneja
    # tanto la comprobación de método como la validación del formulario.
    if request.method == 'POST':
        # Si el formulario es válido (pasa todas las validaciones)
        if form.validate_on_submit():
            try:
                # Delegamos el registro al servicio AuthService.
                # AuthService encapsula la lógica de negocio (persistencia, validaciones).
                user = AuthService.register_user(form.username.data, form.password.data)
                # Post/Redirect/Get: después de un POST exitoso se redirige
                # para evitar reenvío de formularios al recargar la página.
                flash('Registration successful! Please log in.', 'success')
                return redirect(url_for('auth.login'))
            except AuthenticationError as e:
                # Traducción de errores de negocio a mensajes para el usuario.
                # Ejemplo: usuario ya existe.
                flash(str(e), 'error')
        # Si hay errores de validación, re-renderiza con errores y código 400.
        # Las plantillas deberían mostrar form.errors para feedback.
        return render_template('register.html', form=form), 400
    
    # GET request: muestra formulario vacío (código 200 implícito)
    return render_template('register.html', form=form)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login."""
    form = LoginForm()
    
    # Similar patrón: GET muestra formulario; POST procesa credenciales.
    if request.method == 'POST':
        # validate_on_submit() comprueba POST + validadores (incl. CSRF).
        if form.validate_on_submit():
            try:
                # AuthService realiza la autenticación y devuelve el usuario.
                user = AuthService.authenticate_user(form.username.data, form.password.data)
                # Flask-Login: marca al usuario como autenticado en la sesión.
                login_user(user)
                flash('Login successful!', 'success')
                # Redirige a la raíz (Post/Redirect/Get).
                return redirect(url_for('root'))
            except AuthenticationError as e:
                # Credenciales inválidas traducidas a mensaje visible.
                flash(str(e), 'error')
        # Errores de validación o autenticación -> re-render + 400.
        return render_template('login.html', form=form), 400
    
    # GET request: muestra formulario de login
    return render_template('login.html', form=form)

@auth.route('/logout')
@login_required  # Protege la ruta: sólo accesible si el usuario está autenticado.
def logout():
    """Logout the current user."""
    # Flask-Login: termina la sesión/estado de autenticación del usuario.
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))

@auth.route('/dashboard')
@login_required
def dashboard():
    # Página protegida que solo usuarios autenticados pueden ver.
    return render_template('dashboard.html', username=current_user.username) 