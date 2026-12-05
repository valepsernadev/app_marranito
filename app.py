import os
from flask import Flask
from controllers.movimientos import movimientos
from controllers.resumen import resumen
from models.datos import inicializar_db

app = Flask(__name__)

# Initialize DB on startup
inicializar_db()

# Rutas
app.add_url_rule('/', 'index', resumen, methods=['GET'])
app.add_url_rule('/movimientos', 'movimientos_ruta', movimientos, methods=['GET', 'POST'])

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
