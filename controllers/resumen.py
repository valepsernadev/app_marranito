from flask import render_template
from models.datos import obtener_movimientos

def resumen():
    """
    Controlador para mostrar el resumen mensual con la regla 50/30/20
    y cálculo de colchón de emergencia.
    """
    movimientos = obtener_movimientos()
    
    # Inicializar acumuladores
    ingresos_totales = 0.0
    gastos_totales = 0.0
    esenciales_monto = 0.0
    disfrute_monto = 0.0
    ahorro_monto = 0.0
    colchon_monto = 0.0
    
    # Procesar movimientos
    for mov in movimientos:
        valor = float(mov['valor'])
        categoria = mov['categoria'].lower()
        tipo = mov['tipo'].lower()
        
        if tipo == 'ingreso':
            ingresos_totales += valor
        else:  # gasto
            gastos_totales += abs(valor)
            
            if categoria == 'esenciales':
                esenciales_monto += abs(valor)
            elif categoria == 'disfrute':
                disfrute_monto += abs(valor)
            elif categoria in ['ahorro', 'renta-fija', 'renta-variable']:
                ahorro_monto += abs(valor)
            elif categoria == 'colchon':
                colchon_monto += abs(valor)
    
    # Calcular disponible
    disponible = ingresos_totales - gastos_totales
    
    # Calcular metas (50%, 30%, 20% de ingresos)
    esenciales_meta = ingresos_totales * 0.5
    disfrute_meta = ingresos_totales * 0.3
    ahorro_meta = ingresos_totales * 0.2
    
    # Calcular porcentajes reales (respecto a ingresos)
    if ingresos_totales > 0:
        esenciales_porcentaje = int((esenciales_monto / ingresos_totales) * 100)
        disfrute_porcentaje = int((disfrute_monto / ingresos_totales) * 100)
        ahorro_porcentaje = int((ahorro_monto / ingresos_totales) * 100)
    else:
        esenciales_porcentaje = 0
        disfrute_porcentaje = 0
        ahorro_porcentaje = 0
    
    # Estado de cada categoría (OK si no excede meta)
    esenciales_ok = esenciales_monto <= esenciales_meta
    disfrute_ok = disfrute_monto <= disfrute_meta
    ahorro_ok = ahorro_monto >= ahorro_meta  # OK si alcanza la meta
    
    # Colchón de emergencia (3-6 meses de esenciales)
    if esenciales_monto > 0:
        esenciales_promedio = esenciales_monto
        colchon_meses = int(colchon_monto / esenciales_promedio) if esenciales_promedio > 0 else 0
        colchon_meses = min(colchon_meses, 6)  # Capear en 6 meses
        colchon_ok = colchon_meses >= 3
        colchon_porcentaje = int((colchon_meses / 6) * 100)  # Porcentaje de meta (6 meses)
    else:
        esenciales_promedio = 0.0
        colchon_meses = 0
        colchon_ok = False
        colchon_porcentaje = 0
    
    # Armar diccionario de resumen
    resumen_data = {
        'ingresos_totales': ingresos_totales,
        'gastos_totales': gastos_totales,
        'disponible': disponible,
        
        'esenciales_monto': esenciales_monto,
        'esenciales_porcentaje': esenciales_porcentaje,
        'esenciales_meta': esenciales_meta,
        'esenciales_ok': esenciales_ok,
        
        'disfrute_monto': disfrute_monto,
        'disfrute_porcentaje': disfrute_porcentaje,
        'disfrute_meta': disfrute_meta,
        'disfrute_ok': disfrute_ok,
        
        'ahorro_monto': ahorro_monto,
        'ahorro_porcentaje': ahorro_porcentaje,
        'ahorro_meta': ahorro_meta,
        'ahorro_ok': ahorro_ok,
        
        'colchon_total': colchon_monto,
        'colchon_meses': colchon_meses,
        'colchon_porcentaje': colchon_porcentaje,
        'colchon_ok': colchon_ok,
        'esenciales_promedio': esenciales_promedio,
    }
    
    return render_template('index.html', resumen=resumen_data)
