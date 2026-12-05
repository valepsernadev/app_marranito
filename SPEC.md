# SPEC.md

## 1. Problema
Los usuarios tienen dificultad para controlar sus finanzas personales debido a la falta de herramientas organizadas, registrando gastos de forma mental o en notas dispersas. Esto genera incertidumbre sobre el ahorro y el cumplimiento de metas financieras básicas como la regla 50/30/20 y la creación de un colchón de emergencia.

## 2. Usuarios
Persona única que gestiona sus finanzas personales desde un solo computador.

## 3. Historias de usuario
1. Como usuario, quiero registrar mis ingresos y gastos (fecha, descripción, valor, categoría) para tener control de mi flujo de caja.
2. Como usuario, quiero importar un extracto bancario en formato CSV para registrar múltiples movimientos rápidamente.
3. Como usuario, quiero visualizar un resumen mensual que compare mis gastos reales contra la regla 50/30/20 y calcule mi cobertura de colchón de emergencia para tomar mejores decisiones.

## 4. Criterios de aceptación
1.1 CUANDO el usuario registra un movimiento, ENTONCES el sistema lo guarda con la fecha, descripción, valor y categoría especificada.
1.2 CUANDO el usuario importa un CSV, ENTONCES el sistema procesa las filas, marca los gastos en negativo como "por clasificar" y los suma al historial.
1.3 CUANDO el usuario consulta el resumen del mes, ENTONCES el sistema muestra un semáforo (verde/rojo) para cada categoría según la regla 50/30/20.
1.4 CUANDO el usuario consulta el resumen, ENTONCES el sistema calcula el número de meses de gastos esenciales cubiertos (colchón de emergencia).

## 5. Alcance
- Funcionalidades: Registro de movimientos, importación de CSV, resumen 50/30/20, cálculo de colchón de emergencia.
- Exclusiones: Autenticación, IA, gestión de dinero real, recomendaciones personalizadas, histórico complejo a largo plazo.

## 6. Datos
- Tabla `movimientos`: fecha, descripcion, valor, categoria, tipo (ingreso/gasto).

## 7. Definición de terminado
- Todas las funcionalidades implementadas según criterios de aceptación.
- Código cumple con arquitectura MVC y reglas de negocio.
- Funciona correctamente en entorno local con SQLite.
- Bitácora actualizada.

## 8. Respuestas a preguntas abiertas
1. **Formato CSV:** Separador `;`. Columnas: `fecha` (YYYY-MM-DD), `descripcion`, `valor` (negativo para gastos), `saldo`.
2. **Gastos esenciales:** Se calculan sumando todos los movimientos con categoría "esenciales".
3. **Categorías predeterminadas:** esenciales, disfrute, ahorro, colchón, renta fija, renta variable, imprevistos, por clasificar.
4. **Cambiar categoría:** En la lista de movimientos (en la vista de /movimientos), cada item "por clasificar" tendrá un menú desplegable para asignar la categoría correcta y guardar.
5. **Fechas:** Formato estándar YYYY-MM-DD para evitar ambigüedades.
