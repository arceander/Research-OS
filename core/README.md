# Research-OS Core v0.1

**Versión del prototipo:** 0.1.0-draft.1 · **Estado:** prototipo aprobado por el mantenedor (D-019, fase 3). La especificación [0.1.0](../specification/SPECIFICATION.md) está aprobada; este Core no es una release estable ni acredita conformidad completa.

## 1. Objetivo y decisiones de representación

Materializar C-01–C-06 en una instancia sintética sencilla, portable y legible sin IA. Se compararon tres alternativas:

| Alternativa | Beneficio | Límite |
|---|---|---|
| Solo Markdown | Máxima familiaridad para edición humana | Validación de campos y referencias frágil sin convenciones adicionales |
| Solo JSON | Estructura verificable | Instrucciones y recorridos humanos incómodos |
| Markdown + JSON selectivo | Entrada comprensible y registros verificables | Requiere editor de texto y validador opcional |

Se aprobó la tercera (D-019). No hay bases de datos, servicios externos obligatorios, motor vectorial, workflows, scripts de publicación ni sincronización. El índice y gobernanza se integran en el manifiesto para no crear archivos innecesarios. Los registros de estado, decisiones y evidencia quedan separados por su autoridad y frecuencia de actualización. La fuente canónica de cada registro es el JSON correspondiente; la guía no duplica decisiones científicas.

## 2. Contrato físico provisional del perfil sintético

| Contrato | Ruta | Autoridad |
|---|---|---|
| C-01, C-02, C-06 | `manifest.json` | Identidad, versión, módulos, índice de autoridades y gobernanza. El fragmento `#/governance` identifica la sección lógica de gobernanza. |
| C-02 | `README.md`, `AGENTS.md` | Guía humana e instrucciones autorizadas de asistentes, respectivamente. |
| C-03 | `state.json` | Objetivos, fase, resumen operativo, próximos pasos, bloqueos y referencias. |
| C-04 | `decisions.json` | Registro de decisiones, estados, aprobación simulada, contribución y sustituciones. |
| C-05 | `evidence.json` | Registro de evidencia referenciada, procedencia, clasificación, revisión y estado de verificación. |
| C-05 | `artifacts/` | Contenido ficticio local separado; no contiene datos reales. Las referencias remotas/externas no se resuelven en esta fase. |

Los identificadores locales son `DEC-001`, `EV-001` y `ROLE-...`; la identidad de instancia evita confusión entre copias independientes. El validador permite IDs estables sin generar datos personales. No se asignan IDs a través de un servicio central. Se usa fecha ISO 8601. Una fecha/revisión desconocida se representa con null y motivo, donde el perfil lo admite.

El manifiesto declara la versión exacta 0.1.0 de Specification y el commit fijado del estándar, versión del prototipo y módulos/extensiones vacíos. Este perfil excluye por ahora instancias reales o módulos activados para evitar simular compatibilidad todavía no implementada. La política declarativa de permisos no concede acceso técnico. Los roles humanos y las aprobaciones del ejemplo son ficticios.

[core.schema.json](core.schema.json) define el perfil con JSON Schema 2020-12 (https://json-schema.org/draft/2020-12). El esquema comprueba forma y tipos; las relaciones entre registros y la comprobación de rutas y checksum se realizan en el validador, no se presume que JSON Schema pueda demostrar veracidad o privacidad. La representación quedó aprobada mediante D-019 (P-009); los perfiles reales, dependencias de módulos y adaptación a otros alojamientos se desarrollarán por fases.

## 3. Demostración

La carpeta [examples/core-synthetic](../examples/core-synthetic/README.md) es una instancia ficticia, no el Template de fase 6. Puede copiarse completa a otra ubicación para probar lectura/edición convencional sin IA. La referencia de origen al estándar apunta a un commit inmutable; si el servicio remoto no estuviera disponible, se necesitaría una copia autorizada del estándar para consultar su especificación.

Desde la raíz del repositorio, con Python 3.12 y la dependencia de desarrollo autorizada:

```powershell
python -m pip install -r requirements-dev.txt
python tools/core_check.py validate examples/core-synthetic
python tools/core_check.py context examples/core-synthetic
python tools/core_check.py context examples/core-synthetic --decision DEC-001 --evidence EV-001
python -m unittest discover -s tests -v
```

La instalación es opcional: solo se requiere para ejecutar comprobaciones locales, no para consultar o editar los documentos. En Windows, si el comando `python` no existe y está instalado el lanzador, puede emplearse `py -3.12`. No ejecutar la herramienta sobre proyectos reales; el perfil valida únicamente ejemplos sintéticos. Los ejemplos no se publicarán automáticamente ni se conectarán a asistentes. No editar el ejemplo público para registrar una investigación.

## 4. Flujos que materializa el ejemplo

- Entrada: validar la identidad sintética del manifiesto, leer AGENTS, manifiesto y estado; seguir referencias pertinentes. La utilidad cuenta archivos/bytes leídos, no tokens.
- Consulta selectiva: abrir el registro elegido y devolver solo la decisión o referencia solicitada. No leer automáticamente el artefacto. Para comprobar toda la coherencia, usar validación completa.
- Validación: comprobar forma, ID únicos, relaciones, estados de aprobación simulada, sustituciones, dependencias aún desactivadas, rutas locales y checksum del artefacto sintético.
- Edición y portabilidad: editar una copia con herramientas convencionales, validar, conservar registros y reconstruir desde la carpeta sin IA ni dependencia del repositorio central mutable. La utilidad es de solo lectura y no implementa escritura concurrente.
- Los permisos reales, revisión vigente antes de escritura, confidencialidad, retención, desidentificación, incidentes, recuperación y controles de agentes requieren protocolos posteriores. La herramienta solo rechaza formas evidentemente incompatibles con este perfil; no es una barrera de seguridad ni certifica que un archivo marcado sintético/admisible lo sea realmente. Su uso presupone entradas controladas; no procesa materiales de riesgo ni se recomienda para entornos hostiles.

## 5. Evidencias y límites

Consulta [informe de pruebas local](../development/CORE_TEST_REPORT.md) y [suite](../tests/test_core.py). Se han comprobado rutas, tipos, referencias y lectura selectiva sobre una copia sintética. Todavía no se ha probado funcionamiento de dos asistentes, concurrencia real de escritura, permisos GitHub, aislamiento de instancias reales, desidentificación, recuperación de respaldo institucional ni conformidad. La aprobación en datos ficticios no es una aprobación científica real.
