"""Caché por contenido; los errores no se convierten en resultados válidos."""
import streamlit as st
from .datos import RUTA_GOLD
from .estado_datos import preparar_datos


@st.cache_data(show_spinner=False, max_entries=4)
def _procesar(contenido: bytes):
    return preparar_datos(contenido)


def obtener_datos(ruta=RUTA_GOLD):
    with st.spinner('Preparando datos y previsiones...'):
        return _procesar(ruta.read_bytes())
