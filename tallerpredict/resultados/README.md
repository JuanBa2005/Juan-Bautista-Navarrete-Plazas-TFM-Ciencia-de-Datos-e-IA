# Resultados experimentales — TallerPredict

## Finalidad

Conserva las métricas, predicciones, configuraciones, auditorías y gráficos obtenidos durante la etapa de Machine Learning.

## Contenido

Los resultados se organizan dentro de `ml/`:

| Directorio | Descripción |
|---|---|
| [eda/](ml/eda/) | Análisis exploratorio del consumo. |
| [diseno_experimento/](ml/diseno_experimento/) | Configuración y particiones temporales. |
| [baselines/](ml/baselines/) | Evaluación de métodos de referencia. |
| [primer_modelo/](ml/primer_modelo/) | Resultados de Ridge y comparaciones. |
| [random_forest/](ml/random_forest/) | Resultados de Random Forest. |
| [validacion_temporal/](ml/validacion_temporal/) | Comparaciones por ventana y análisis de errores. |
| [protocolo_final/](ml/protocolo_final/) | Protocolo congelado de evaluación final. |
| [evaluacion_final/](ml/evaluacion_final/) | Métricas, predicciones y decisión de la evaluación final. |

## Uso dentro del proyecto

Estos artefactos justifican la elección de la media móvil de tres meses para el MVP. Deben conservarse como evidencia experimental: no sobrescribir la evaluación final ni utilizar sus resultados para reajustar el método seleccionado.

## Documentación relacionada

- [Entrega 03 — Machine Learning](../../docs/entregas/03_machine_learning.md)
- [Scripts experimentales](../scripts/etapa_3/)
