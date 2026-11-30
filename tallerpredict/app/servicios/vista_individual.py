"""Transformaciones de presentación; no modifica el motor predictivo."""
import pandas as pd


def preparar_serie(serie, prevision, meses=None):
    """Selecciona observaciones y añade una fila futura claramente etiquetada."""
    observada = serie.sort_values('month_date')[['month_date', 'consumo']].copy()
    if meses is not None:
        if meses not in (6, 12, 24):
            raise ValueError('Periodo histórico no válido.')
        observada = observada.tail(meses)
    observada['tipo'] = 'Observado'
    futura = pd.DataFrame({'month_date': [prevision['mes_prediccion']],
                           'consumo': [prevision['prediccion']], 'tipo': ['Previsión']})
    return pd.concat([observada, futura], ignore_index=True)


def exportar_individual(serie, prevision):
    """Exporta el histórico completo y la previsión sin redondear."""
    tabla = preparar_serie(serie, prevision)
    for campo in ('part_code', 'part_name', 'unit'):
        tabla[campo] = prevision[campo]
    tabla['month_date'] = tabla['month_date'].dt.strftime('%Y-%m')
    tabla = tabla[['part_code', 'part_name', 'unit', 'month_date', 'tipo', 'consumo']]
    tabla.columns = ['codigo', 'repuesto', 'unidad', 'mes', 'tipo', 'consumo']
    return tabla.to_csv(index=False, sep=';', decimal=',').encode('utf-8-sig')