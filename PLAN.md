# PLAN.md

## 1. Archivos
- `app.py`: Punto de entrada, configuración de Flask y registro de controladores.
- `controllers/`: Manejadores de peticiones (ej. `movimientos.py`, `resumen.py`).
- `models/datos.py`: Capa de persistencia, consultas SQLite para la tabla `movimientos`.
- `models/reglas.py`: Lógica de negocio (cálculos 50/30/20, colchón, validaciones).
- `templates/`: Plantillas HTML (Jinja2) siguiendo el diseño base.
- `static/estilos.css`: Hoja de estilos del proyecto.
- `requirements.txt`: Dependencias del proyecto (Flask).

## 2. Datos
- `movimientos`:
    - `id` (INTEGER, PK)
    - `fecha` (TEXT, YYYY-MM-DD)
    - `descripcion` (TEXT)
    - `valor` (REAL, negativo para gastos)
    - `categoria` (TEXT, ej. "esenciales", "disfrute", "ahorro", "por clasificar")
    - `tipo` (TEXT, "ingreso" o "gasto")

## 3. Tareas
### Historia 1: Registrar ingresos y gastos
- [x] T1 (datos): Crear tabla `movimientos` en `models/datos.py`.
- [x] T2 (backend): Implementar función de inserción en `models/datos.py` y controlador de registro en `controllers/movimientos.py`.
- [x] T3 (frontend): Crear formulario de registro en `templates/movimientos.html`.
- [x] Defecto 1 (backend): Agregar ruta `/` en `app.py` que redirige a `/movimientos`.
- [x] Defecto 2 (backend): Agregar validación de fecha en `models/reglas.py` y aplicar en `controllers/movimientos.py`.

### Historia 2: Importar extracto bancario
- [ ] T4 (datos): Implementar inserción masiva en `models/datos.py`.
- [ ] T5 (backend): Crear lógica en `controllers/movimientos.py` para procesar CSV y categorizar como "por clasificar" usando `models/reglas.py`.
- [ ] T6 (frontend): Añadir campo de carga de archivo en `templates/movimientos.html`.
- [ ] T7 (backend): Implementar actualización de categoría en `controllers/movimientos.py` para items "por clasificar".

### Historia 3: Resumen mensual
- [ ] T8 (backend): Implementar cálculo 50/30/20 en `models/reglas.py`.
- [ ] T9 (backend): Implementar cálculo de colchón de emergencia en `models/reglas.py`.
- [ ] T10 (backend): Desarrollar controlador de resumen en `controllers/resumen.py`.
- [ ] T11 (frontend): Crear vista de resumen en `templates/index.html` mostrando semáforos y colchón.

## 4. Decisiones
1. **Centralización de lógica**: Toda la lógica financiera y de negocio se ubica exclusivamente en `models/reglas.py`, dejando `controllers/` solo para el flujo de la aplicación y `models/datos.py` para el SQL.
2. **Categorización**: Los movimientos importados se marcan automáticamente como "por clasificar" al insertarse, delegando al usuario la reclasificación manual en la interfaz de movimientos, tal como pide la especificación.
3. **Validación de fecha**: Se implementó validación de fecha en servidor (models/reglas.py) para verificar formato YYYY-MM-DD y que sea una fecha válida. El controlador captura errores y los muestra en la plantilla.
