# Base de datos SQL — TallerPredict

## Finalidad

Contiene los scripts de creación del esquema relacional de PostgreSQL y de importación de los siete CSV de origen.

## Contenido

| Archivo | Descripción |
|---|---|
| [esquema_taller_postgresql.sql](esquema_taller_postgresql.sql) | Tablas, claves, restricciones, índices y vistas `current_stock` y `monthly_consumption`. |
| [datos_taller.sql](datos_taller.sql) | Carga de CSV mediante `\copy`, sincronización de secuencias y comprobación del número de registros dentro de una transacción. |

## Uso dentro del proyecto

Con PostgreSQL disponible, la base de datos `taller_predict` creada y las tablas de destino vacías, ejecutar desde `tallerpredict/`:

```powershell
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/esquema_taller_postgresql.sql
psql -X -v ON_ERROR_STOP=1 -U postgres -d taller_predict -f sql/datos_taller.sql
```

La instrucción `\copy` requiere el cliente `psql`; las rutas de los CSV son relativas al directorio de trabajo. No repetir la carga sobre tablas ya pobladas.

La base de datos constituye la capa relacional del proyecto; la versión actual del MVP Streamlit lee el CSV Gold local.

## Documentación relacionada

- [Documentación técnica](../README.md)
- [Datos de origen](../datos/)
- [Entrega 02 — Datos y preparación](../../docs/entregas/02_datos_y_preparacion.md)
