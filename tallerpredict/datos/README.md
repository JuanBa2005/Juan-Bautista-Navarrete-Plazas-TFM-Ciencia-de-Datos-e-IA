# Datos — TallerPredict

## Finalidad

Almacena la muestra histórica cedida por el taller y los conjuntos de datos procesados para el análisis y la predicción de consumo mensual de repuestos.

## Contenido

| Archivo de origen | Descripción |
|---|---|
| `vehicles.csv` | Vehículos. |
| `work_orders.csv` | Órdenes de trabajo. |
| `repair_types.csv` | Tipos de reparación. |
| `repair_events.csv` | Reparaciones realizadas. |
| `parts.csv` | Catálogo de repuestos. |
| `part_usage.csv` | Consumo de repuestos por reparación. |
| `inventory_movements.csv` | Movimientos de inventario. |

En [processed/](processed/) se almacenan los siete CSV Silver, el [dataset Gold](processed/gold_consumo_mensual_repuestos.csv) y el [informe de calidad](processed/reporte_calidad.json).

## Uso dentro del proyecto

El [script de preparación](../scripts/etapa_2/preparar_datos.py) transforma los CSV de origen en Silver y Gold. Gold es la entrada de la experimentación predictiva y del motor integrado en Streamlit. No editar manualmente los datos de referencia para realizar pruebas.

La publicación debe respetar la autorización del taller: no revelar su identidad, la de clientes ni la de vehículos. Verificar que las claves internas no permitan su identificación; la presencia de códigos no garantiza anonimización.

## Documentación relacionada

- [Entrega 02 — Datos y preparación](../../docs/entregas/02_datos_y_preparacion.md)
- [Documentación técnica](../README.md)
