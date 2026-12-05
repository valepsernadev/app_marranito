import re
from datetime import datetime

def determinar_tipo(valor):
    return "ingreso" if float(valor) > 0 else "gasto"

def validar_fecha(fecha):
    """
    Valida que la fecha esté en formato YYYY-MM-DD.
    Retorna tupla (es_válida, mensaje_error).
    """
    if not fecha:
        return False, "La fecha es requerida."
    
    # Validar formato con regex
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', fecha):
        return False, "La fecha debe estar en formato YYYY-MM-DD (ej: 2024-12-05)."
    
    # Validar que sea una fecha real
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
        return True, ""
    except ValueError:
        return False, "La fecha ingresada no es válida (ej: 2024-02-30 no existe)."
