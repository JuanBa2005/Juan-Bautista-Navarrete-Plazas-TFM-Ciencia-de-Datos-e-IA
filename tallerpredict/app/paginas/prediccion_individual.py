"""Pantalla individual de TallerPredict."""
import logging
import altair as alt
import streamlit as st
from componentes import cabecera, menu_operativo, pie_pagina, pantalla_error
from servicios.datos import cargar_gold, reconstruir_historico
from servicios.predicciones import predecir_global, predecir_individual, obtener_historico
from servicios.vista_individual import preparar_serie, exportar_individual


def fmt(valor):
    return f'{valor:.2f}'.replace('.', ',')


def guardar_seleccion():
    st.session_state['repuesto_seleccionado'] = st.session_state['individual_codigo']


try:
    historico = reconstruir_historico(cargar_gold())
    global_ = predecir_global(historico)
    etiquetas = dict(zip(global_['part_code'], global_['part_name']))
    codigos = list(etiquetas)
    elegido = st.session_state.get('repuesto_seleccionado')
    if elegido not in etiquetas:
        elegido = codigos[0]
    # La clave persistente no pertenece a un widget y sobrevive a la navegación.
    st.session_state['repuesto_seleccionado'] = elegido
    st.session_state['individual_codigo'] = elegido
    prevision = predecir_individual(historico, elegido)
    serie = obtener_historico(historico, elegido)
except (OSError, ValueError) as error:
    logging.getLogger(__name__).warning('No se pudo preparar la vista individual: %s', error)
    pantalla_error('No se han podido cargar los datos o calcular la previsión. Comprueba el dataset Gold.')
    st.stop()

cabecera()
menu_operativo()
st.title('🔍 Predicción individual de repuestos')
referencia = prevision['mes_referencia']
mes = prevision['mes_prediccion']
unidad = prevision['unit']
st.info(f'Muestra histórica. Referencia: {referencia:%m/%Y}. Previsión: {mes:%m/%Y}. No corresponde al mes siguiente a la fecha actual.')
st.selectbox('Seleccionar repuesto', codigos, format_func=lambda x: f'{x} — {etiquetas[x]}', key='individual_codigo', on_change=guardar_seleccion)
st.subheader(prevision['part_name'])
st.caption(f'{elegido} · Unidad de medida: {unidad}')
st.metric(f'Consumo previsto ({mes:%m/%Y})', f"{fmt(prevision['prediccion'])} {unidad}")
if prevision['prediccion'] == 0:
    st.info('La previsión es cero; esto no garantiza ausencia de demanda.')

st.subheader('Consumos utilizados en la previsión')
columnas = st.columns(3)
for col, campo, fecha in zip(columnas, ['consumo_t_2', 'consumo_t_1', 'consumo_t'], serie['month_date'].tail(3)):
    col.metric(fecha.strftime('%m/%Y'), f'{fmt(prevision[campo])} {unidad}')

st.subheader('Evolución histórica y previsión')
periodo = st.selectbox('Periodo histórico', ['6 meses', '12 meses', '24 meses', 'Completo'], index=3, key='individual_periodo')
meses = {'6 meses': 6, '12 meses': 12, '24 meses': 24, 'Completo': None}[periodo]
trazado = preparar_serie(serie, prevision, meses)
base = alt.Chart(trazado).encode(
    x=alt.X('month_date:T', title='Mes', axis=alt.Axis(format='%m/%Y', labelAngle=-45)),
    y=alt.Y('consumo:Q', title=f'Consumo ({unidad})', scale=alt.Scale(zero=True)),
    color=alt.Color('tipo:N', title=None, scale=alt.Scale(domain=['Observado', 'Previsión'], range=['#64748B', '#176C76'])),
    tooltip=[alt.Tooltip('month_date:T', title='Mes', format='%m/%Y'), alt.Tooltip('consumo:Q', title='Consumo', format='.2f'), alt.Tooltip('tipo:N', title='Tipo')])
observado = base.transform_filter(alt.datum.tipo == 'Observado').mark_line(point=True)
futuro = base.transform_filter(alt.datum.tipo == 'Previsión').mark_point(filled=True, size=160, shape='diamond')
st.altair_chart((observado + futuro).properties(height=320), use_container_width=True)
st.caption('La marca de previsión se distingue de la serie observada; no representa un consumo real.')

with st.container(border=True):
    st.subheader('¿Cómo se obtiene la predicción?')
    st.latex(r'\widehat{y}_{t+1}=\frac{y_{t-2}+y_{t-1}+y_t}{3}')
    valores = [fmt(prevision[c]) for c in ('consumo_t_2', 'consumo_t_1', 'consumo_t')]
    st.write(f"({' + '.join(valores)}) / 3 ≈ {fmt(prevision['prediccion'])} {unidad}")
    st.caption('Los valores se muestran con dos decimales; el cálculo conserva la precisión original.')

with st.expander('Consultar histórico y previsión en tabla'):
    tabla = trazado.copy()
    tabla['month_date'] = tabla['month_date'].dt.strftime('%m/%Y')
    tabla = tabla.rename(columns={'month_date': 'Mes', 'consumo': f'Consumo ({unidad})', 'tipo': 'Tipo'})
    st.dataframe(tabla, hide_index=True, use_container_width=True, column_config={f'Consumo ({unidad})': st.column_config.NumberColumn(format='%.2f')})
st.download_button('Descargar histórico completo y previsión (CSV)', exportar_individual(serie, prevision), file_name=f'historico_{elegido}_{mes:%Y-%m}.csv', mime='text/csv', key='individual_csv')
st.caption('La estimación de consumo no constituye una recomendación directa de compra.')
if st.button('Volver a predicción global', key='individual_volver_global'):
    st.switch_page('paginas/prediccion_global.py')
pie_pagina()