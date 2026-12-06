# TallerPredict — Código, datos y resultados

Este directorio reúne los datos históricos de muestra, su preparación, los experimentos de Machine Learning los SQL de importación a PostgreSQL, la aplicación Streamlit y las pruebas UX. La documentación académica está **fuera de esta carpeta**, en `../docs/entregas/`.

## Estructura actual

```text
tallerpredict/
├── app/                  # Streamlit, páginas y servicios
├── .streamlit/            # configuración visual
├── pruebas/ux/            # aceptación e informe de regresión
├── datos/                # siete CSV de origen y processed/ (Silver, Gold, informe de calidad)
├── scripts/
│   ├── etapa_2/          # preparar_datos.py
│   ├── etapa_3/          # EDA, particiones, baselines, Ridge, Random Forest, validación temporal, protocolo y verificación
│   └── etapa_4/          # pruebas UX y validar_mvp.py
├── resultados/ml/       # resultados de las ocho fases experimentales
├── sql/                 # esquema e importación PostgreSQL
├── requirements.txt
├── requirements-ml.txt
├── .python-version
├── requirements-ux.txt
├── VERSIONES1.md
└── VERSIONES2.md
```

## Importación (PostgreSQL, con `psql`)

1. Abre una terminal **en la carpeta `tallerpredict`** (la que contiene `sql/`, `datos/` y `validacion_datos_taller.json`).
2. Crea la base de datos si no existe (por ejemplo, `createdb -U postgres taller_predict`).
3. Ejecuta:

```powershell
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/esquema_taller_postgresql.sql
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/datos_taller.sql
```

```bash
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/esquema_taller_postgresql.sql
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/datos_taller.sql
```

**Importante:** `\copy` es una orden del cliente `psql`, no una sentencia SQL estándar; no funcionará pegándola en el editor de consultas de pgAdmin. Las rutas `datos/*.csv` se resuelven respecto del directorio desde el que ejecutas `psql`. `\copy` lee los archivos desde tu ordenador y no requiere privilegios de superusuario ni acceso del servidor a la carpeta. Se ejecuta sobre **tablas vacías**: repetir la importación sobre las mismas tablas dará errores de claves únicas/primarias.

Los CSV incluyen `id` y el mecanismo `COPY FROM` de PostgreSQL acepta los valores explícitos de una columna `GENERATED ALWAYS AS IDENTITY`; el script sincroniza después las secuencias para futuras inserciones. Todas las cargas y las verificaciones de cantidad se ejecutan dentro de una sola transacción.

Si la base de datos usa otro esquema en vez de `public`, adapta los prefijos `public.` del SQL de carga.

## Aplicación Streamlit (MVP)

Desde este directorio, con un entorno virtual activado:

```powershell
python --version
python -m pip install -r requirements-ux.txt
python -m pip check
python scripts/etapa_4/validar_mvp.py
python -m streamlit run app/streamlit_app.py
```

Abrir `http://localhost:8501`. El informe de regresión incluido registra Python 3.14.4; `.python-version` indica 3.12.10. Verificar la versión efectiva y alinear la declaración antes de probar una instalación limpia. Las versiones directas de Streamlit, pandas, NumPy y Altair están fijadas en `requirements-ux.txt`, que incluye también `requirements.txt` (psycopg). No se necesita un servidor PostgreSQL activo para la interfaz.

La aplicación lee `datos/processed/gold_consumo_mensual_repuestos.csv`; no modifica los CSV ni requiere volver a entrenar modelos. Resultado esperado: 80 previsiones (41 positivas, 39 cero), histórico de 2.880 filas, referencia 12/2023 y previsión 01/2024.

El validador genera `pruebas/ux/resultado_regresion.json`. Consultar el [plan de aceptación](pruebas/ux/plan_aceptacion.md) y la [Entrega 04](../docs/entregas/04_diseno_frontal_ux.md). Las pruebas automatizadas no certifican la interfaz gráfica ni la usabilidad real.

## Versiones y reproducibilidad

La configuración técnica y la evolución del entorno de desarrollo se encuentran documentadas en los siguientes archivos:

- [VERSIONES1.md](VERSIONES1.md): esquema PostgreSQL e importación de CSV.
- [VERSIONES2.md](VERSIONES2.md): preparación de datos y Machine Learning.
- [VERSIONES3.md](VERSIONES3.md): diseño frontal UX, integración, validación y reproducibilidad del MVP.

Para instalar y ejecutar la versión funcional actual de TallerPredict, consultar preferentemente `VERSIONES3.md`, manteniendo los documentos anteriores como referencia histórica de las distintas etapas del proyecto.