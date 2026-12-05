# Bitácora

- Historia 1, T2 (backend): Implementado controlador de movimientos, reglas de negocio para determinar tipo de movimiento y configuración inicial de app.py. Archivos creados: app.py, controllers/movimientos.py, models/reglas.py, requirements.txt.
- Historia 1: Se creó la interfaz de usuario (templates/base.html, templates/movimientos.html, static/estilos.css) para registrar y listar movimientos.
- Defecto 1 (backend): Corregido app.py - Agregada ruta `/` que redirige a `/movimientos`. Importados Flask redirect y url_for.
- Defecto 2 (backend): Corregido models/reglas.py - Agregada función `validar_fecha(fecha)` que valida formato YYYY-MM-DD y que sea una fecha válida. Corregido controllers/movimientos.py - Agregada validación de fecha antes de guardar, captura errores y los pasa a la plantilla. Corregido templates/movimientos.html - Agregado bloque para mostrar mensaje de error si existe.
