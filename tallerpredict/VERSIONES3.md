# Versiones y reproducibilidad de TallerPredict

## Estado actual

- **Etapa 02:** preparación local de los CSV a Silver/Gold y esquema PostgreSQL, documentados en `VERSIONES1.md` y en la Entrega 02.
- **Etapa 03:** análisis exploratorio, baselines, Ridge, Random Forest, validación temporal y evaluación final **ya ejecutados**. Se mantiene la media móvil de tres meses como método seleccionado. Consultar `VERSIONES2.md` y la Entrega 03.
- **Etapa 04:** diseño frontal y experiencia de usuario **implementados** mediante Streamlit, con las pantallas de inicio, predicción global e individual, filtros, gráficos, exportación CSV, gestión de errores y caché compartida.
- **MVP:** integrado con los servicios Python y el dataset Gold. La importación de nuevos datos y la predicción de vehículos se mantienen como funcionalidades futuras (pantallas «Próximamente»).
- **PostgreSQL:** se conserva el esquema y el procedimiento de importación de las etapas anteriores. La aplicación UX utiliza el CSV Gold local y no necesita una conexión activa a PostgreSQL.

## Versiones del entorno y dependencias declaradas

El informe `pruebas/ux/resultado_regresion.json`, generado el **1 de diciembre de 2026**, registra Python **3.14.4** como versión utilizada en las pruebas de regresión UX. En el ZIP revisado, `.python-version` todavía declara **3.12.10**, correspondiente a la especificación de las etapas anteriores. Para el MVP se toma como referencia el entorno registrado en el informe; comprobar `python --version` y alinear `.python-version` con la versión efectivamente verificada. Esto no implica que todos los experimentos anteriores se hayan ejecutado con Python 3.14.4.

| Dependencia | Versión fijada | Archivo | Finalidad |
|---|---|---|---|
| `psycopg[binary]` | 3.3.9 | `requirements.txt` | Conexión Python/PostgreSQL. |
| `pandas` | 3.1.1 | `requirements-ml.txt`, `requirements-ux.txt` | Preparación y tratamiento de datos. |
| `numpy` | 2.4.6 | `requirements-ml.txt`, `requirements-ux.txt` | Operaciones numéricas y validación. |
| `scikit-learn` | 1.9.1 | `requirements-ml.txt` | Experimentación y evaluación de modelos. |
| `matplotlib` | 3.11.2 | `requirements-ml.txt` | Visualización durante el análisis y ML. |
| `streamlit` | 1.67.0 | `requirements-ux.txt` | Interfaz web y navegación del MVP. |
| `altair` | 6.3.0 | `requirements-ux.txt` | Gráficos interactivos de las previsiones. |

`requirements-ml.txt` y `requirements-ux.txt` incluyen `requirements.txt` mediante `-r requirements.txt`. Para ejecutar el frontal basta con instalar `requirements-ux.txt`; no es necesario instalar las bibliotecas específicas de experimentación ML ni iniciar PostgreSQL. Las versiones de Streamlit, pandas y Altair coinciden con las registradas en el informe de regresión citado; las restantes proceden de los archivos de dependencias declarados.

## Instalación y ejecución desde `tallerpredict/`

Con la versión de Python del entorno UX verificado instalada, desde Windows PowerShell:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-ux.txt
python -m pip check
python -m streamlit run app/streamlit_app.py
```

En Linux/macOS, la activación del entorno virtual se realiza con `source .venv/bin/activate`. La aplicación estará disponible normalmente en `http://localhost:8501`. Ejecutar desde `tallerpredict/` permite cargar la configuración de `.streamlit/config.toml`.

La fuente de datos es `datos/processed/gold_consumo_mensual_repuestos.csv`. No es necesario regenerar el Gold para ejecutar el MVP con la muestra incluida. Para reproducir las etapas anteriores, consultar `VERSIONES1.md`, `VERSIONES2.md` y los documentos de entrega correspondientes.

## Validación y reproducibilidad del MVP

Desde `tallerpredict/`, con el entorno virtual activado:

```powershell
python scripts/etapa_4/validar_mvp.py
```

El validador ejecuta las comprobaciones del motor predictivo, la vista global, la vista individual y la consolidación UX. Genera `pruebas/ux/resultado_regresion.json` y comprueba la integridad del Gold mediante SHA-256 antes y después de las pruebas.

Resultados de referencia de la muestra incluida, registrados en el informe del 1 de diciembre de 2026:

- Regresión automatizada: **4/4 scripts superados**; huella del Gold conservada.
- Dataset Gold: **2.640 registros**; histórico reconstruido: **2.880 registros**, correspondientes a 80 repuestos y 36 meses por repuesto.
- Mes de referencia: diciembre de 2023; mes previsto: enero de 2024.
- **80 previsiones**: 41 positivas y 39 iguales a cero. Coincidencia entre la vista global y la individual.
- Previsión de `REP-0001`: aproximadamente **4,33 ud**.

La regresión valida los servicios y la coherencia de los resultados, pero no certifica por sí sola el funcionamiento gráfico ni la usabilidad. Consultar `pruebas/ux/plan_aceptacion.md` y `../docs/entregas/04_diseno_frontal_ux.md` para las comprobaciones funcionales, las evidencias y la distinción entre evaluación real y escenarios sintéticos de usabilidad.

## Límites de fijar versiones y preservación de resultados

Las versiones directas están fijadas con `==` en los archivos `requirements*.txt`, pero no constituyen un lockfile completo con hashes. La reproducibilidad bit a bit entre plataformas requiere controlar también las dependencias transitivas, los binarios, el sistema operativo y la versión de Python. Para comprobar una instalación limpia, utilizar un entorno virtual independiente y repetir la regresión y las comprobaciones manuales de Streamlit.

La optimización mediante caché y las mejoras UX no modifican el método predictivo ni los resultados de la Entrega 03. **No volver a ejecutar** `python scripts/etapa_3/preparar_evaluacion_final.py --ejecutar-evaluacion-final`: la evaluación final ya se completó. Para auditar esa etapa sin reentrenar, utilizar `python scripts/etapa_3/verificar_entrega_03.py` con las dependencias ML instaladas.

Las previsiones corresponden al mes posterior al último mes observado de la muestra histórica, no al mes posterior a la fecha actual. Estiman consumo, no cantidades de compra ni necesidades de stock garantizadas.

## Datos de la muestra y continuidad documental

Se mantienen las condiciones de autorización y anonimización descritas en la Entrega 02. Antes de publicar datos, exportaciones, capturas o informes de pruebas, comprobar que no contienen información que permita identificar al taller, sus clientes o sus vehículos, ni credenciales o rutas privadas.

Este documento amplía, sin sustituir, los registros de versiones de las etapas anteriores:

- [VERSIONES1.md](VERSIONES1.md): esquema PostgreSQL e importación de CSV.
- [VERSIONES2.md](VERSIONES2.md): preparación de datos y Machine Learning.
- `VERSIONES3.md`: diseño frontal UX, integración del MVP y validación.
- [README técnico](README.md) y [Entrega 04 — Diseño frontal UX](../docs/entregas/04_diseno_frontal_ux.md).
