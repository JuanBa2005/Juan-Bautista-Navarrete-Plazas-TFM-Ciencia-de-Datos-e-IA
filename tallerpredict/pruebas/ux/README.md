# Evidencias de aceptación UX

Desde `tallerpredict/`, ejecutar `python scripts/etapa_4/validar_mvp.py` para completar parte de `pruebas/ux/plan_aceptacion.md`. El JSON generado recoge salidas técnicas, versiones y huellas Gold; no equivale a aprobación del MVP. Revisar las salidas antes de publicar: pueden contener rutas locales en caso de error.

Para F16–F18 usar una copia desechable del proyecto, no el repositorio principal. Detener cualquier otra instancia que use esa copia. Conservar una copia del Gold antes de modificarlo y restaurarla al finalizar; no confirmar archivos de prueba en Git. Para F18 puede añadirse 1 a las cinco columnas de consumo (lag_1_units, lag_2_units, lag_3_units, rolling_3_units, target_next_month_units) de todas las filas de REP-0001 en la copia, igual que hace comprobar_consolidacion_ux.py. La previsión debería aumentar en 1 ud y retornar al valor original al restaurar. Forzar una nueva ejecución de la página con un widget o recarga tras cada cambio.

No se incluyen capturas ni resultados de usuarios simulados. Las pruebas quedan pendientes hasta que se ejecuten en el entorno real.
