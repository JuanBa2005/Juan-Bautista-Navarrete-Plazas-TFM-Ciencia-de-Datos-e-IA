# Pruebas y evidencias — TallerPredict

## Finalidad

Reúne la documentación de control de calidad y las evidencias de aceptación del MVP. Los scripts ejecutables de comprobación se mantienen en `scripts/etapa_4/`.

## Contenido

| Elemento | Descripción |
|---|---|
| [ux/README.md](ux/README.md) | Instrucciones y precauciones para las pruebas UX. |
| [plan_aceptacion.md](ux/plan_aceptacion.md) | Casos funcionales, robustez, usabilidad y criterios de aceptación. |
| [resultado_regresion.json](ux/resultado_regresion.json) | Registro técnico de la ejecución automatizada, versiones y huellas del Gold. |

## Uso dentro del proyecto

Desde `tallerpredict/` y con el entorno virtual configurado:

```powershell
python scripts/etapa_4/validar_mvp.py
```

El comando ejecuta los cuatro scripts de regresión y actualiza el informe JSON. Las pruebas técnicas no sustituyen las comprobaciones gráficas ni las evaluaciones con usuarios reales. Las sesiones sintéticas deben identificarse como simulaciones.

Realizar las pruebas que alteren datos sobre una copia independiente y revisar las evidencias antes de publicarlas.

## Documentación relacionada

- [Scripts de validación](../scripts/etapa_4/)
- [Entrega 04 — Diseño frontal UX](../../docs/entregas/04_diseno_frontal_ux.md)
