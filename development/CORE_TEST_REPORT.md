# Core v0.1 — Evidencia de ejecución local (Fase 3)

**Fecha:** 2026-12-29 · **Prototipo:** 0.1.0-draft.1 · **Especificación:** 0.1.0.  
**Objeto:** caso sintético de inventario de tarjetas geométricas; sin datos, personas o estudios reales. Las decisiones y permisos de ejemplo son simulados.  
**Entorno observado:** Linux, Python 3.12.16, jsonschema 4.26.0. No se afirma que haya sido probado en Windows.  
**Procedimiento:** ejecutar desde raíz `python -m unittest discover -s tests -v`; validar y leer contextos con `python tools/core_check.py validate examples/core-synthetic` y `python tools/core_check.py context examples/core-synthetic [--decision DEC-001] [--evidence EV-001]`. Código y fixture quedan versionados en el mismo incremento; repetir en la revisión a evaluar.

## Resultados observados

**26 pruebas unitarias: 26 superadas, 0 fallidas** (ejecución local, 4.777 s en la ejecución registrada). No son las 12 pruebas integrales V del Master Plan; son comprobaciones parciales reproducibles ligadas al prototipo.

| Grupo | Casos en suite | Resultado observado / evidencia |
|---|---|---|
| Estructura y transporte | 01–02 | Esquema válido; una copia trasladada valida sin cambiar rutas. |
| Recuperación selectiva | 03–05 | Inicial solo tres archivos; una selección abre el registro pertinente; no lee contenido del artefacto. |
| Versión y autoridad | 06–10 | Bloquea versión incompatible, origen mutable a main, módulo no implementado, autoridad alterada y clave JSON duplicada. |
| Integridad y decisiones | 11–18 | Bloquea IDs duplicados, referencias inexistentes, aprobación ausente o rol asistente; distingue propuesta de aprobación; exige estado del predecesor; valida sustitución correcta; detecta ciclo de procedencia. |
| Artefactos y límites | 19–23 | Detecta checksum alterado, traversal, enlace simbólico, localizador no admisible y petición de referencia no admisible. |
| Verificación y fechas | 24–25 | Bloquea verificación sin método y fecha inválida. |
| Lectura sin escritura | 26 | Hashes de archivos antes/después no cambian. |

### Medición de recuperación

Comparación dentro del mismo fixture, en una ejecución local. Se contabilizan bytes UTF-8 efectivamente leídos de la instancia (no el esquema de validación ni consumo de tokens de una IA).

| Operación | Archivos de instancia | Bytes leídos |
|---|---:|---:|
| Validación de todos los archivos de ejemplo (incluye guía y artefacto) | 7 | 7519 |
| Contexto inicial (manifiesto, instrucciones, estado) | 3 | 4017 |
| Contexto inicial + decisión y referencia de evidencia seleccionadas | 5 | 5379 |

La lectura inicial reduce bytes frente a una validación exhaustiva del **mismo ejemplo**, pero las operaciones tienen propósitos distintos. No es una comparación de exactitud, latencia o tokens contra una IA, ni establece eficacia científica. La utilidad abre un registro JSON entero si necesita un registro que contiene; no abre otros registros ni obtiene automáticamente el archivo de evidencia.

### Trazabilidad y pendientes

| Escenario del Master Plan | Estado en fase 3 |
|---|---|
| V-01 inicialización adaptativa | Parcial: manifiesto y perfil; no existe entrevista. |
| V-02 aislamiento | No probado: copia local no equivale a aislamiento de permisos/instancias. |
| V-03 nueva conversación | Parcial: recuperación determinista por herramienta, no prueba de una IA sin memoria. |
| V-04 dos asistentes | No probado. |
| V-05 concurrencia y recuperación | No probado; herramientas de lectura solamente. |
| V-06 cambio contradictorio | Parcial: pruebas estructurales de propuesta/aprobación/sustitución; no control efectivo de escritura. |
| V-07 datos y desidentificación | Parcial: rechazo de localizadores estructuralmente inseguros/no admisibles; no detecta identificadores ni garantiza anonimato. |
| V-08 módulos | No probado; perfil bloquea activación hasta disponer del contrato de módulos. |
| V-09 versionado | Parcial: referencia exacta y rechazo de main; no migración ni publicación de versión. |
| V-10 portabilidad sin IA | Parcial: copia de carpeta y validación con herramienta convencional sin IA; no recuperación de datos institucionales ni ejercicio de usuario real. |
| V-11 eficiencia | Parcial: bytes y archivos observados; sin tokens, exactitud de recuperación, umbrales o repetición entre modelos. |
| V-12 usuario no técnico | No probado con participantes. |

X-01 (duplicación/referencias/estados) y X-02 (rutas y clasificación declarada) tienen pruebas parciales. X-03 (dependencias de módulos) y X-04 (restauración tras migración) pendientes. Estas limitaciones impiden una declaración de conformidad estable. Las decisiones de DSR sobre evaluación integral, umbrales y pilotaje se concretarán antes de la evaluación, no se infieren de esta ejecución.

**Riesgo residual:** una entrada puede mentir sobre su origen, clasificación, rol o aprobación. El validador no analiza contenidos, permisos efectivos, amenazas concurrentes ni privacidad; no debe ejecutarse sobre datos reales. El uso local se limita al fixture controlado. Una ruta comprobada en un entorno adversarial podría cambiar entre comprobación y lectura; se requiere un modelo de seguridad y controles de escritura/lectura en la fase 4.
