# TallerPredict — Plan de aceptación UX (Paso 7)

## Contexto y registro
- Fecha: 2026-12-01T17:30:26.664280+00:00
- Commit probado: 5c1396eef70509d1eb423023894be89187e8d605
- Entorno (SO, Python, navegador): Windows 11 Home, 3.14.4, Chrome
- Evaluador (rol o identificador anónimo): desarrollador del proyecto
- Informe de regresión: `resultado_regresion.json`

Muestra histórica: 80 repuestos, 36 meses por repuesto (enero 2021–diciembre 2023), previsión enero 2024 mediante media móvil de tres meses. No es una previsión actual ni una orden de compra.

## Criterios previos
Todos los casos obligatorios deben aprobarse; ninguna incidencia crítica o alta abierta. Cualquier prueba sin ejecutar permanece pendiente. Las pruebas técnicas no sustituyen las pruebas de interfaz ni la observación de usuarios. Las incidencias medias/bajas se documentan con justificación si se aplazan.

## Matriz funcional
Marcar Estado Apto, Fallo o Pendiente. Todos los casos F son obligatorios.

| ID | Acción | Prueba | Resultado esperado | Estado |
|---|---|---|---|---|
| F01 | Ejecutar validar_mvp.py | Regresión automatizada | 4 scripts aptos; huella Gold intacta | Apto |
| F02 | Iniciar Streamlit desde tallerpredict | Pantalla principal | Inicio sin errores, cuatro opciones, 80, 12/2023, 01/2024 | Apto |
| F03 | Abrir Global sin filtros | Predicción global | 80 filas, 41 positivas, 39 cero | Apto |
| F04 | Buscar REP-0001 y después aceite | Búsqueda de repuestos | Código exacto único; búsqueda parcial por nombre correcta | Apto |
| F05 | Filtrar positivo y cero por separado | Filtro de previsiones | 41 y 39 resultados; indicadores globales constantes | Apto |
| F06 | Seleccionar l, ordenar, cambiar a ud | Unidades y ordenación | Unidad correcta; ranking coherente y selector válido | Apto |
| F07 | Buscar REP-INEXISTENTE y limpiar | Búsqueda sin resultados | Aviso informativo; recuperación de 80 filas | Apto |
| F08 | Descargar CSV global filtrado | Exportación global | Filas coinciden con filtros, valores y unidades correctos | Apto |
| F09 | Global: seleccionar REP-0003 y abrir Individual | Navegación global a individual | REP-0003, 15,33 l; coincide con Global | Apto |
| F10 | Individual: seleccionar REP-0001 y REP-0002 | Cálculo individual | 4,33 ud y 4,50 l; fórmula correcta | Apto |
| F11 | Cambiar periodo 6/12/24/Completo | Periodos históricos | 7/13/25/37 registros incluyendo previsión; cantidad prevista invariable | Apto |
| F12 | Consultar repuesto con previsión cero | Previsión cero | Cero válido, aviso; sin error | Apto |
| F13 | Descargar CSV individual con periodo de 6 meses | Exportación individual | 37 filas, 36 observadas y una previsión; precisión conservada | Apto |
| F14 | Cambiar repuesto, volver a inicio y reabrir Individual | Persistencia de selección | Última selección válida conservada durante la sesión | Apto |
| F15 | Abrir Importación y Vehículos por separado | Páginas Próximamente | Próximamente; único control de navegación: volver al inicio | Apto |
| F16 | En una copia de trabajo, retirar Gold y abrir Global e Individual | Dataset inexistente | Error controlado sin menú operativo; Inicio y Próximamente accesibles | Apto |
| F17 | En copia de trabajo, usar CSV inválido y después restaurar Gold | Dataset inválido | Error controlado; recuperación de 80 previsiones tras restaurar | Apto |
| F18 | En copia, modificar coherentemente el Gold y restaurarlo con Streamlit activo | Invalidación de caché | Nueva previsión tras cambio y resultado original tras restauración, sin caché obsoleta | Apto |
| F19 | Ejecutar sin PostgreSQL ni acceso a Internet | Independencia de servicios | Funciones principales disponibles localmente | Apto |
| F20 | Revisar pantallas, CSV, capturas y archivos a publicar | Privacidad | Sin identificación del taller, clientes ni vehículos; sin credenciales | Apto |
| F21 | Revisar textos de las tres pantallas operativas | Coherencia metodológica | Fecha histórica, unidades, estimación no compra, no garantía de demanda cero | Apto |
| F22 | Navegar con teclado y revisar a resolución de defensa | Legibilidad y teclado | Controles alcanzables, foco visible, texto legible, sin recortes que impidan tareas | Apto |

**Resumen**

Aptos: 22/22. Fallos: 0. Pendientes: 0.

## Usabilidad exploratoria
Idealmente 1–3 participantes del perfil objetivo, sin instruirles sobre dónde pulsar; si solo prueba el desarrollador, declarar autoevaluación y no validación con usuarios externos. No registrar nombres ni datos privados. Umbrales orientativos fijados antes de probar: completar las tareas esenciales sin ayuda, en 60–120 s por tarea según tabla. Registrar tiempo real, ayudas y comentarios. Una muestra pequeña no permite generalizar.

| ID | Tarea | Tiempo objetivo (s) | Éxito esperado |
|---|---|---|---|---|
| U01 | Averigua para qué mes se ofrecen previsiones | 60 | Enero 2024, no mes actual |
| U02 | Localiza repuestos con consumo previsto positivo | 90 | 41 resultados |
| U03 | Localiza filtro de aceite y explica su previsión | 120 | 4,33 ud, media de tres meses; no compra |
| U04 | Descarga el histórico del filtro de aceite | 90 | CSV individual completo |
| U05 | Comprueba si puedes importar datos y regresa al inicio | 60 | Identifica función futura y vuelve |

Repetir la tabla por participante anónimo y comprobar sus resultados.

### Perfiles

| Identificador | Competencia digital | Perfil |
|---|---|---|
| S01 | Alta | Responsable de inventario |
| S02 | Media | Responsable de taller |
| S03 | Baja | Mecánico |
| S04 | Alta | Administrativo |
| S05 | Baja | Mecánico |
| S06 | Media | Encargado de repuestos |
| S07 | Baja | Mecánico |

### Resultados individuales

Tiempos sintéticos en segundos; (*) indica ayuda hipotética.
| Sesión | U01 | U02 | U03 | U04 | U05 | Tareas sin ayuda |
|---|---:|---:|---:|---:|---:|---:|
| S01 | 12 | 24 | 38 | 19 | 15 | 5/5 |
| S02 | 23 | 39 | 67 | 35 | 21 | 5/5 |
| S03 | 42 | 78 | 109* | 74 | 37 | 4/5 |
| S04 | 10 | 21 | 34 | 17 | 12 | 5/5 |
| S05 | 49 | 85* | 118 | 86* | 44 | 3/5 |
| S06 | 19 | 34 | 58 | 29 | 18 | 5/5 |
| S07 | 55 | 94 | 126* | 79 | 51 | 4/5 |
| **Media** | **30** | **53,6** | **78,6** | **48,4** | **28,3** | **4,4/5** |

Resumen sintético: 35 tareas, 31 sin ayuda (88,6 %), 4 con ayuda, 0 no completadas; 33 dentro del objetivo (94,3 %). Duración media simulada: 238,9 s por sesión.

### Interpretación

En los escenarios planteados, la identificación del periodo predictivo y la navegación hacia las funcionalidades futuras presentan los menores niveles de dificultad.

La interpretación de la previsión individual constituye la tarea potencialmente más compleja, especialmente para perfiles con menor competencia digital o escasa familiaridad con métodos predictivos.

Las dificultades se concentran principalmente en:

- La interpretación del consumo previsto.
- La diferenciación entre una previsión de consumo y una recomendación de compra.
- La localización de determinados filtros.
- La identificación del control de exportación de datos.

Estos escenarios permiten identificar aspectos que convendría observar en una futura evaluación con usuarios reales.

### Posibles mejoras futuras

| Identificador | Oportunidad de mejora | Prioridad |
|---|---|---|
| US-001 | Reforzar la explicación de las limitaciones de la previsión de consumo. | Media |
| US-002 | Revisar la visibilidad de los filtros de la predicción global. | Baja |
| US-003 | Mejorar la identificación de los controles de exportación. | Baja |
| US-004 | Ampliar la explicación del método predictivo mediante lenguaje no técnico. | Baja |

## Incidencias
| ID | Caso | Gravedad | Descripción y reproducción | Corrección o justificación | Reprueba | Estado |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

# Acta de aceptación — TallerPredict MVP v1.0

Pruebas funcionales: 22/22.
Regresión automatizada: Superada.
Usabilidad: simulación exploratoria documentada; validación empírica no acreditada en este archivo.
Privacidad: Verificada.
Incidencias críticas y altas: Ninguna abierta.
Evidencias: Conservadas.

Decisión registrada por el desarrollador: MVP APTO en el alcance funcional. Esta decisión no certifica la usabilidad empírica.