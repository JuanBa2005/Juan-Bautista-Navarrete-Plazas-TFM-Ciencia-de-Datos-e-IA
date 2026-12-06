# TallerPredict — TFM de Ciencia de Datos e Inteligencia Artificial

Este repositorio contiene `docs/` (entregas académicas) y `tallerpredict/` (datos, SQL, scripts y resultados, aplicación y pruebas).

## Estado de las entregas

- [`docs/entregas/01_ideas_producto.md`](docs/entregas/01_ideas_producto.md): propuestas iniciales, incluida SmartStock Auto.
- [`docs/entregas/02_datos_y_preparacion.md`](docs/entregas/02_datos_y_preparacion.md): origen, preparación, calidad y dataset Gold.
- [`docs/entregas/03_machine_learning.md`](docs/entregas/03_machine_learning.md): experimento completo, baselines, Ridge, Random Forest, validación temporal, evaluación final y decisión para MVP.
- [`docs/entregas/04_diseno_frontal_ux.md`](docs/entregas/04_diseno_frontal_ux.md): diseño del frontal y experiencia de usuario (UX), justificación de Streamlit, flujo de navegación, mockups de la aplicación, diseño de las funcionalidades predictivas y continuidad hacia el MVP final.

**Ruta correcta de trabajo:** entrar en `tallerpredict/` antes de ejecutar los comandos de Python o SQL. Consulta [`tallerpredict/README.md`](tallerpredict/README.md) y los documentos [`VERSIONES1.md`](tallerpredict/VERSIONES1.md) y [`VERSIONES2.md`](tallerpredict/VERSIONES2.md).

**Datos:** muestra parcial de un taller de Lorca, con nombre comercial confidencial. Revisar las condiciones de uso y publicación de la Entrega 02 antes de compartir registros de forma pública.

## MVP funcional

TallerPredict permite consultar la previsión global e individual de consumo de repuestos mediante una media móvil de tres meses. La muestra contiene 80 repuestos y 36 meses de histórico; la previsión corresponde a enero de 2024, no al mes siguiente a la fecha actual. Incluye filtros, gráficos, exportación CSV y páginas informativas de futuras funcionalidades.

Desde la raíz del repositorio, con un entorno virtual activado:

```powershell
cd tallerpredict
python -m pip install -r requirements-ux.txt
python scripts/etapa_4/validar_mvp.py
python -m streamlit run app/streamlit_app.py
```

Abrir `http://localhost:8501`. El MVP no necesita PostgreSQL activo. El [README técnico](tallerpredict/README.md) explica el entorno y la ejecución. Las [pruebas de aceptación](tallerpredict/pruebas/ux/plan_aceptacion.md) distinguen la regresión, los casos funcionales y los escenarios sintéticos de usabilidad.

### Versiones y reproducibilidad

La evolución técnica de TallerPredict se documenta mediante diferentes archivos de versiones, que reflejan el estado del proyecto en cada una de sus etapas de desarrollo.

- [VERSIONES1.md](tallerpredict/VERSIONES1.md): configuración inicial, esquema PostgreSQL e importación de los datos.
- [VERSIONES2.md](tallerpredict/VERSIONES2.md): preparación de datos, experimentación con modelos, evaluación predictiva y reproducibilidad de Machine Learning.
- [VERSIONES3.md](tallerpredict/VERSIONES3.md): diseño frontal UX, integración mediante Streamlit, dependencias de la aplicación, validación funcional y reproducibilidad del MVP.

Estos documentos permiten mantener la trazabilidad de las decisiones técnicas, las dependencias utilizadas y los procedimientos necesarios para reproducir las distintas etapas de TallerPredict.

## Organización y documentación del repositorio

Los principales directorios de TallerPredict disponen de documentación específica para facilitar la comprensión, navegación y mantenimiento del proyecto.

| Directorio | Finalidad |
|---|---|
| [docs/](docs/README.md) | Documentación académica y recursos visuales. |
| [tallerpredict/](tallerpredict/README.md) | Núcleo técnico del proyecto. |
| [app/](tallerpredict/app/README.md) | Aplicación Streamlit y servicios predictivos. |
| [datos/](tallerpredict/datos/README.md) | Datos originales, preparación y datasets procesados. |
| [pruebas/](tallerpredict/pruebas/README.md) | Validación funcional, regresión y aceptación del MVP. |
| [resultados/](tallerpredict/resultados/README.md) | Resultados experimentales de Machine Learning. |
| [scripts/](tallerpredict/scripts/README.md) | Scripts de procesamiento, experimentación y validación. |
| [sql/](tallerpredict/sql/README.md) | Esquema relacional e importación de datos en PostgreSQL. |

Esta organización facilita la mantenibilidad, la reproducibilidad y la futura evolución de TallerPredict hacia prácticas de MLOps.