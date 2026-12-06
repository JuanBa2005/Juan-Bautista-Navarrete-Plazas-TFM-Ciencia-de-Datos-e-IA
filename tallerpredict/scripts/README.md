# Scripts — TallerPredict

## Finalidad

Agrupa los programas Python por etapa de desarrollo, desde la preparación de datos hasta la validación del MVP.

## Contenido

| Etapa | Scripts y finalidad |
|---|---|
| [etapa_2/](etapa_2/) | `preparar_datos.py`: generación de Silver, Gold e informe de calidad. |
| [etapa_3/](etapa_3/) | Análisis exploratorio, diseño experimental, baselines, Ridge, Random Forest, validación temporal y evaluación final. |
| [etapa_4/](etapa_4/) | Comprobaciones del motor predictivo, vistas global e individual, consolidación UX y validación conjunta. |

### Etapa 3 — Machine Learning

- `analisis_exploratorio_gold.py` y `preparar_experimento_ml.py`: análisis y particiones.
- `evaluar_baselines.py`, `entrenar_primer_modelo.py` y `entrenar_random_forest.py`: experimentación.
- `validar_modelos_temporal.py`: validación por ventanas temporales.
- `preparar_evaluacion_final.py`: protocolo y evaluación final bajo condiciones controladas.

### Etapa 4 — Validación del MVP

`validar_mvp.py` ejecuta los cuatro scripts `comprobar_*.py` y registra los resultados técnicos en `pruebas/ux/resultado_regresion.json`.

## Uso dentro del proyecto

Ejecutar desde `tallerpredict/`, con las dependencias de la etapa correspondiente instaladas. Para verificar el MVP:

```powershell
python scripts/etapa_4/validar_mvp.py
```

No repetir la evaluación final de ML como parte de la regresión UX ni sobrescribir sus resultados. La automatización CI/CD y los pipelines MLOps quedan como posibles mejoras futuras.

## Documentación relacionada

- [Documentación técnica](../README.md)
- [Entregas académicas](../../docs/entregas/)
- [Plan de aceptación UX](../pruebas/ux/plan_aceptacion.md)
