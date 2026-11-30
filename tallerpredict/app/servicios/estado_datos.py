"""Preparación común de datos, independiente de Streamlit."""
from io import BytesIO
from .datos import cargar_gold, reconstruir_historico
from .predicciones import predecir_global


def preparar_datos(contenido: bytes):
    gold = cargar_gold(BytesIO(contenido))
    historico = reconstruir_historico(gold)
    return historico, predecir_global(historico)


def seleccionar_prevision(previsiones, codigo):
    filas = previsiones.loc[previsiones['part_code'].eq(codigo)]
    if len(filas) != 1:
        raise ValueError('Repuesto inexistente o duplicado.')
    return filas.iloc[0].copy()


def seleccion_valida(valor, opciones):
    if not opciones:
        raise ValueError('No hay opciones disponibles.')
    return valor if valor in opciones else opciones[0]
