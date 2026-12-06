# Aplicación — TallerPredict

## Finalidad

Contiene la interfaz Streamlit del MVP y los servicios Python que conectan los datos preparados con el método predictivo seleccionado.

## Contenido

| Elemento | Descripción |
|---|---|
| [streamlit_app.py](streamlit_app.py) | Punto de entrada y controlador de navegación. |
| [componentes.py](componentes.py) | Componentes visuales y controles reutilizables. |
| [paginas/](paginas/) | Inicio, predicción global, predicción individual y páginas Próximamente. |
| [servicios/](servicios/) | Validación de datos, reconstrucción histórica, predicciones, caché y tratamiento de información para las vistas. |

## Uso dentro del proyecto

Las dos vistas predictivas comparten la media móvil de tres meses. Permiten consultar, filtrar, visualizar y exportar previsiones. La importación de datos y la predicción de vehículos se presentan como funcionalidades futuras.

Desde `tallerpredict/`, con el entorno virtual configurado:

```powershell
python -m streamlit run app/streamlit_app.py
```

La aplicación utiliza el CSV Gold local; no necesita una conexión activa a PostgreSQL para la demostración del MVP.

## Documentación relacionada

- [Documentación técnica](../README.md)
- [Dependencias UX](../requirements-ux.txt)
- [Entrega 03 — Machine Learning](../../docs/entregas/03_machine_learning.md)
- [Entrega 04 — Diseño frontal UX](../../docs/entregas/04_diseno_frontal_ux.md)
