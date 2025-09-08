# app/blueprints/auth/__init__.py
from flask import Blueprint

# Crea el blueprint de autenticación
auth = Blueprint(
    "auth", __name__,
    # Especifica dónde encontrar templates y archivos estáticos
    template_folder="../../templates/auth",  # Ruta relativa a templates
    static_folder="../../static"             # Ruta relativa a archivos estáticos
)

# Importa las rutas después de crear el blueprint para evitar importaciones circulares
from . import routes
