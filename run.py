# run.py
import os
from app import create_app
from dotenv import load_dotenv

# Carga las variables de entorno desde el archivo .env
load_dotenv()

# Crea la aplicación Flask usando el factory pattern
app = create_app()

if __name__ == '__main__':
    # Ejecuta la aplicación solo si este archivo se ejecuta directamente
    # DEBUG se activa solo en desarrollo para recarga automática y mejor debugging
    app.run(debug=os.getenv("FLASK_ENV") == "development")
