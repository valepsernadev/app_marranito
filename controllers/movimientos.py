from flask import render_template, request, redirect, url_for
from models.datos import guardar_movimiento, obtener_movimientos
from models.reglas import determinar_tipo, validar_fecha

def movimientos():
    error_mensaje = None
    
    if request.method == 'POST':
        fecha = request.form['fecha']
        descripcion = request.form['descripcion']
        valor = request.form['valor']
        categoria = request.form['categoria']
        
        # Validar fecha antes de procesar
        es_valida, mensaje = validar_fecha(fecha)
        if not es_valida:
            error_mensaje = mensaje
        else:
            # Si fecha es válida, procesar movimiento
            try:
                valor_float = float(valor)
                tipo = determinar_tipo(valor_float)
                guardar_movimiento(fecha, descripcion, valor_float, categoria, tipo)
                return redirect(url_for('movimientos_ruta'))
            except ValueError:
                error_mensaje = "El valor debe ser un número válido."
    
    movimientos = obtener_movimientos()
    return render_template('movimientos.html', movimientos=movimientos, error_mensaje=error_mensaje)
