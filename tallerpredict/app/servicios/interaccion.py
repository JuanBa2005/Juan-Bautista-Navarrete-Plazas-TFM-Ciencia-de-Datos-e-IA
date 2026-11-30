"""Mensajes y controles comunes de las vistas predictivas."""
import logging
import streamlit as st
from .estado_datos import seleccion_valida

ERRORES_DATOS = (OSError, ValueError, UnicodeError, KeyError, TypeError, OverflowError)


def mensaje_error(error):
    logging.getLogger(__name__).warning('Error de datos o previsión (%s)', type(error).__name__, exc_info=True)
    if isinstance(error, FileNotFoundError):
        return 'No se encuentra el dataset Gold. Comprueba que esté disponible y vuelve al inicio.'
    if isinstance(error, PermissionError):
        return 'No se puede acceder al dataset Gold. Comprueba los permisos del archivo.'
    if isinstance(error, OSError):
        return 'No se ha podido leer el dataset Gold. Comprueba que el archivo sea accesible.'
    return 'No se han podido validar los datos o calcular las previsiones. Comprueba el dataset Gold.'


def contexto_temporal(referencia, mes):
    st.info(f'Muestra histórica. Referencia: {referencia:%m/%Y}. Previsión: {mes:%m/%Y}. No corresponde al mes siguiente a la fecha actual.')
    st.caption('Método: media móvil de tres meses. Horizonte: un mes')


def aviso_consumo():
    st.caption('Las previsiones son estimaciones de consumo, no recomendaciones de compra. Una previsión cero no garantiza ausencia de demanda.')


def ajustar_selector(clave, opciones):
    if clave in st.session_state:
        valor = st.session_state[clave]
        correcto = seleccion_valida(valor, opciones)
        if valor != correcto:
            st.session_state[clave] = correcto
