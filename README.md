# Marranito - App de Finanzas Personales

Control financiero personal basado en la regla 50/30/20.

## Requisitos

- Python 3.9+
- Flask 3.0.0

## Instalación Local

```bash
# Instalar dependencias
python -m pip install -r requirements.txt

# Ejecutar la app
python app.py
```

Abre `http://localhost:5000` en tu navegador.

## Estructura

```
app_marranito/
├── app.py                 # Aplicación Flask
├── models/
│   ├── datos.py          # Base de datos SQLite
│   └── reglas.py         # Lógica de negocio
├── controllers/
│   ├── movimientos.py    # Rutas de movimientos
│   └── resumen.py        # Rutas de resumen
├── templates/
│   ├── base.html         # Plantilla base
│   ├── index.html        # Página de resumen
│   └── movimientos.html  # Página de movimientos
└── static/
    └── estilos.css       # Estilos
```

## Tecnología

- **Backend:** Flask + SQLite3
- **Frontend:** HTML + CSS + Jinja2
- **Base de datos:** SQLite (datos.db, local)

## Características

- Registrar ingresos y gastos con categoría
- Ver resumen mensual vs regla 50/30/20
- Cálculo de fondo de emergencia (colchón)
- Interfaz responsive adaptable a celular

## Despliegue en Vercel

La app está configurada para desplegar en Vercel con:
- `vercel.json` - Configuración de Vercel
- Base de datos SQLite persistente
- Variables de entorno automáticas

## Notas

- Los datos se guardan localmente en `datos.db`
- No requiere autenticación
- Soporta un usuario único
