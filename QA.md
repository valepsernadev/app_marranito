# QA.md - Reporte de Pruebas Historia 1 (Revisión 2)

## 1. Resumen Ejecutivo

Se revisó la implementación de la **Historia 1: Registrar ingresos y gastos** contra los criterios de aceptación de SPEC.md y las reglas de AGENTS.md.

**Resultado General:**
- Criterios de Historia 1: 1 / 1 cumplen ✅
- Defectos encontrados: 0
- Reglas de arquitectura: 9 / 9 cumplen ✅

---

## 2. Criterios de Aceptación - Historia 1

### Criterio 1.1
**Enunciado:** CUANDO el usuario registra un movimiento, ENTONCES el sistema lo guarda con la fecha, descripción, valor y categoría especificada.

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `models/datos.py` líneas 26-34 - Función `guardar_movimiento()` que inserta en BD con todos los campos
- Archivo: `controllers/movimientos.py` líneas 20-24 - Controlador captura datos, valida y guarda
- Archivo: `templates/movimientos.html` líneas 12-23 - Formulario con inputs para fecha, descripción, valor, categoría
- Archivo: `templates/movimientos.html` líneas 25-47 - Lista de movimientos muestra datos guardados

**Pasos para comprobar en navegador:**
1. Abrir http://localhost:5000
2. Será redirigido a http://localhost:5000/movimientos
3. Completar el formulario "Registrar Movimiento":
   - Fecha: 2024-12-05
   - Descripción: Compra supermercado
   - Valor: -50000
   - Categoría: Esenciales
4. Hacer clic en "Guardar"
5. Verificar que el movimiento aparezca en la tabla "Lista de Movimientos" con los datos exactos ingresados

---

## 3. Verificación de Reglas de Arquitectura (AGENTS.md)

### Regla 1: Solo models/datos.py usa sqlite3

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `models/datos.py` línea 1 - Importa sqlite3
- Archivo: `controllers/movimientos.py` - No importa sqlite3
- Archivo: `models/reglas.py` - No importa sqlite3
- Archivo: `templates/movimientos.html` - No contiene Python

---

### Regla 2: Los cálculos y validaciones van en models/reglas.py

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `models/reglas.py` líneas 4-5 - Función `determinar_tipo(valor)` calcula tipo de movimiento
- Archivo: `models/reglas.py` líneas 7-24 - Función `validar_fecha(fecha)` valida formato y existencia de fecha
- Archivo: `controllers/movimientos.py` línea 3 - Importa ambas funciones de reglas
- Archivo: `controllers/movimientos.py` líneas 15-16 - Llama a validar_fecha antes de procesar

---

### Regla 3: Los controladores no llevan SQL ni cálculos de negocio

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `controllers/movimientos.py` - No contiene `import sqlite3` ni consultas SQL
- Archivo: `controllers/movimientos.py` línea 2 - Importa funciones de datos para delegar operaciones
- Archivo: `controllers/movimientos.py` línea 3 - Importa funciones de reglas para validaciones
- El controlador solo orquesta: recibe datos → valida → llama modelos → renderiza/redirige

---

### Regla 4: Las plantillas solo muestran, no calculan

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `templates/movimientos.html` líneas 37-45 - Loop simple sin cálculos
  ```jinja2
  {% for mov in movimientos %}
  <tr>
      <td>{{ mov['fecha'] }}</td>
      <td>{{ mov['descripcion'] }}</td>
      <td>{{ mov['valor'] }}</td>
      <td>{{ mov['categoria'] }}</td>
      <td>{{ mov['tipo'] }}</td>
  </tr>
  {% endfor %}
  ```
- No hay filtros, condicionales, ni lógica de negocio

---

### Regla 5: Archivo app.py crea la app y registra controladores

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `app.py` línea 4 - `app = Flask(__name__)`
- Archivo: `app.py` línea 7 - Registra ruta `/` que redirige a `/movimientos`
- Archivo: `app.py` línea 8 - Registra ruta `/movimientos` con el controlador
- Archivo: `app.py` líneas 11-13 - Inicializa BD antes de ejecutar

---

### Regla 6: Base de datos se llama datos.db y se crea sola

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `models/datos.py` línea 3 - `DB_PATH = 'datos.db'`
- Archivo: `models/datos.py` líneas 10-24 - `inicializar_db()` con `CREATE TABLE IF NOT EXISTS`
- Archivo: `app.py` línea 12 - Llama `inicializar_db()` al arrancar

---

### Regla 7: Tabla movimientos tiene estructura correcta

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `models/datos.py` líneas 13-22 - Tabla con columnas: id, fecha, descripcion, valor, categoria, tipo
- Coincide exactamente con PLAN.md especificación

---

### Regla 8: requirements.txt contiene solo flask

**Resultado:** ✅ CUMPLE

**Evidencia:**
- Archivo: `requirements.txt` - Contiene una sola línea: `flask`

---

### Regla 9: Textos en español y responsive

**Resultado:** ✅ CUMPLE

**Evidencia - Español:**
- Archivo: `templates/movimientos.html` línea 4 - "Registrar Movimiento"
- Archivo: `templates/movimientos.html` línea 25 - "Lista de Movimientos"
- Archivo: `templates/movimientos.html` línea 23 - Botón "Guardar"
- Opciones de categoría en español

**Evidencia - Responsive:**
- Archivo: `templates/base.html` línea 5 - Viewport meta tag: `<meta name="viewport" content="width=device-width, initial-scale=1.0">`
- Archivo: `static/estilos.css` línea 2 - `width: 100%;` para table
- Formulario sin width fijo permite adaptarse a pantalla

---

## 4. Defectos Identificados

**Total de defectos encontrados:** 0

Todos los defectos reportados en la revisión anterior han sido resueltos.

---

## 5. Cambios desde Última Revisión

### Defecto 1 (CRÍTICO): Falta ruta `/` en app.py - **RESUELTO** ✅

**Estado anterior:** NO CUMPLE  
**Estado actual:** CUMPLE

**Cambio realizado:**
- Archivo: `app.py` línea 7
- Se agregó: `app.add_url_rule('/', 'index', lambda: redirect(url_for('movimientos_ruta')))`
- Ahora la raíz redirige a `/movimientos`, haciendo la app accesible

**Evidencia:**
- Se agregó import de `redirect` y `url_for` en línea 1 de app.py

---

### Defecto 2 (ALTO): Falta validación de fecha en servidor - **RESUELTO** ✅

**Estado anterior:** NO CUMPLE  
**Estado actual:** CUMPLE

**Cambios realizados:**
1. Archivo: `models/reglas.py` - Se agregó función completa `validar_fecha(fecha)` (líneas 7-24)
   - Valida formato YYYY-MM-DD con regex
   - Verifica que sea una fecha real con datetime
   - Retorna tupla (es_válida, mensaje_error)

2. Archivo: `controllers/movimientos.py` - Se integró validación (líneas 15-17)
   - Importa función validar_fecha (línea 3)
   - Llama a validar_fecha antes de procesar (línea 15)
   - Captura error_mensaje si validación falla (línea 17)

3. Archivo: `templates/movimientos.html` - Se agregó bloque de error (líneas 6-10)
   - Muestra mensaje de error al usuario si la fecha es inválida

**Evidencia:**
- Línea de BITACORA.md: "Defecto 2 (backend): Corregido models/reglas.py... Corregido controllers/movimientos.py... Corregido templates/movimientos.html"

---

## 6. Verificación de Funcionalidad Completa

| Aspecto | Resultado | Evidencia |
|---------|-----------|-----------|
| Formulario captura fecha | ✅ CUMPLE | templates/movimientos.html línea 13 |
| Formulario captura descripción | ✅ CUMPLE | templates/movimientos.html línea 14 |
| Formulario captura valor | ✅ CUMPLE | templates/movimientos.html línea 15 |
| Formulario captura categoría | ✅ CUMPLE | templates/movimientos.html líneas 16-21 |
| Validación fecha en servidor | ✅ CUMPLE | models/reglas.py líneas 7-24 |
| Determinación tipo (ingreso/gasto) | ✅ CUMPLE | models/reglas.py líneas 4-5 |
| Guardado en BD | ✅ CUMPLE | models/datos.py líneas 26-34 |
| Lectura desde BD | ✅ CUMPLE | models/datos.py líneas 36-42 |
| Visualización en tabla | ✅ CUMPLE | templates/movimientos.html líneas 25-47 |
| Redirección tras guardar | ✅ CUMPLE | controllers/movimientos.py línea 24 |
| Manejo de errores | ✅ CUMPLE | templates/movimientos.html líneas 6-10 |

---

## 7. Métricas Finales

**Criterios de Historia 1:** 1 / 1 cumplen (100%) ✅

**Reglas de Arquitectura:** 9 / 9 cumplen (100%) ✅

**Defectos por Severidad:**
- Críticos: 0
- Altos: 0
- Medios: 0
- Bajos: 0

**Total defectos:** 0

---

## 8. Lista de Defectos Ordenada por Gravedad

Ninguno. Todos los defectos de la revisión anterior han sido resueltos.

---

## 9. Pasos Prácticos para Validar en el Navegador

### Escenario 1: Registrar un gasto válido
1. Ejecutar: `python app.py`
2. Ir a: http://localhost:5000
3. Completar formulario:
   - Fecha: 2024-12-05
   - Descripción: Supermercado
   - Valor: -50000
   - Categoría: Esenciales
4. Clic "Guardar"
5. Verificar que aparezca en lista con valor negativo y tipo "gasto"

### Escenario 2: Registrar un ingreso válido
1. Ir a: http://localhost:5000/movimientos
2. Completar formulario:
   - Fecha: 2024-12-01
   - Descripción: Salario
   - Valor: 2000000
   - Categoría: Ahorro
3. Clic "Guardar"
4. Verificar que aparezca con valor positivo y tipo "ingreso"

### Escenario 3: Validación de fecha inválida
1. Intentar acceder via consola del navegador (F12) para interceptar
2. O usar curl: `curl -X POST http://localhost:5000/movimientos -d "fecha=2024-13-01&descripcion=test&valor=100&categoria=esenciales"`
3. Verificar que muestre error: "La fecha ingresada no es válida"

### Escenario 4: Validación de formato de fecha
1. Intentar con fecha: `12-25-2024` (formato incorrecto)
2. Verificar que muestre error: "La fecha debe estar en formato YYYY-MM-DD"

---

## 10. Conclusión

La **Historia 1 está completamente implementada y funcional**. 

✅ El criterio de aceptación 1.1 se cumple: el usuario puede registrar movimientos con fecha, descripción, valor y categoría.

✅ La arquitectura MVC se mantiene correctamente: datos en models/datos.py, reglas en models/reglas.py, flujo en controllers, presentación en templates.

✅ Todos los defectos de la revisión anterior han sido resueltos.

**La Historia 1 está lista para producción.**

---

**Reporte generado:** 2024-12-05  
**Revisor:** Tester del equipo  
**Estado:** ✅ APROBADO
