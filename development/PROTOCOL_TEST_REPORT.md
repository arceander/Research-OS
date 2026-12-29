# Research-OS — Evidencias de la fase 4

**Fecha:** 2026-12-29 · **Specification:** 0.1.0 · **Core:** 0.1.0-draft.1 aprobado · **Protocolos de desarrollo aprobados:** 0.1.0-draft.1 (D-020/D-021).  
**Línea base:** Core integrado en main, commit e892a10a399bac5e9ac2a0b7e941f64e8ce7e61e (D-019).  
**Entorno local:** Linux, Python 3.12.16, jsonschema 4.26.0, Git 2.56.1. No redes, permisos o conectores reales en la suite nueva. Identidades, solicitudes y datos son exclusivamente ficticios.

## Artefactos y procedimiento reproducible

- [Security Protocol](../protocols/SECURITY_PROTOCOL.md) y [Agent Protocol](../protocols/AGENT_PROTOCOL.md).
- [Simulador](../tools/protocol_sim.py) y [suite](../tests/test_protocol_sim.py): laboratorio en memoria, roles y admisiones emitidos por controlador ficticio, aprobación vinculada al contenido/actor/revisión, bloqueo y registros sin payload. No es servicio, autenticador ni sistema de control de acceso; no ejecutar con datos reales.
- Core y ejemplo heredados de fase 3, sin cambiar sus contratos ni archivos. Para repetir, desde raíz, en entorno local de pruebas con Git y Python 3.12 y dependencias de desarrollo ya autorizadas: `python -m unittest discover -s tests -v`. La prueba Git crea repositorio temporal **sin remoto**; la prueba de recuperación elimina únicamente un archivo de copia desechable.
- El laboratorio no exige proveedor de IA, nuevas dependencias (respecto a Core) ni automatizaciones remotas. El código de simulación no accede a archivos ni red. Se comprobó la suite con el Core descargado exactamente de la línea base anterior.

## Resultados observados

**62 pruebas superadas, 0 fallidas**: 26 regresiones del Core y 36 nuevas (4.109 s en la ejecución registrada). El resultado no es número de requisitos de conformidad ni prueba de seguridad efectiva de GitHub.

| Grupo / pruebas nuevas | Procedimiento y criterio esperado | Resultado observado / evidencia |
|---|---|---|
| 01–08 | Identidad, instancia y destino; comparar política declarada con permiso efectivo simulado; denegar sin ambas; admitir lectura legítima solo a destino simulado | Superadas; sin cambio de revisión en denegaciones/consulta, sin devolver payload en lectura |
| 09–19 | Bloquear contenido aun sin patrones si no hay revisión; prohibición e incertidumbre; correo, posibles indicios indirectos en ES/EN/EU, falso negativo intencional, metadatos, formato no soportado; cambio/vigencia/revisor del contenido | Superadas; no se devuelve texto detectado; las regex no identifican todos los riesgos |
| 20–25 | Avance ordinario y propuesta legítima; impedir cambio de autoridad disfrazado; preservar decisión anterior; exigir aprobación humana válida | Superadas; prueba de aprobación humana simula adición de historial; no autentica firma ni semántica científica |
| 26–30 | Vincular aprobación crítica a actor/contenido/vigencia; impedir repetición y que texto de evidencia otorgue permisos | Superadas; publicación es solo simulación de previsualización, sin red; no prueba de comportamiento de LLM |
| 31–32 | Dos actores ficticios sobre la misma revisión; conflicto y recuperación sobre revisión actual con nueva revisión del cambio; dos hilos simultáneos | Superadas; un cambio se aplica, otro se bloquea, sin sobrescritura silenciosa en el laboratorio |
| 33 | Comprobar snapshot y detectar modificación; mantener copia intacta | Superada; hash comprueba consistencia, no autenticidad frente a atacante que pueda cambiar contenido y hash |
| 34 | Git real en repositorio temporal: dos candidatos con misma base, actualización condicionada al SHA esperado | Superada; segundo cambio devuelve error y la referencia sigue en primer candidato. No prueba autorización remota |
| 35 | Sustituir marcadores inventados repetidos por códigos coherentes y ocultar un indicador de correo en un borrador | Superada; permanece pendiente de revisión humana; no se deduce anonimato |
| 36 | Copiar Core, simular pérdida en copia de trabajo, restaurar desde copia independiente a un destino distinto y verificar bytes, esquema/relaciones y contexto selectivo | Superada; archivos y contexto coinciden; no prueba backup institucional, cifrado, RTO/RPO ni restauración remota |

## Cobertura y evaluación pendiente

| Requisito / escenario | Evidencia y estado |
|---|---|
| RO-001/007/020, V-02, X-02 | Parcial: reglas y denegación in-memory; no se han probado dos repositorios privados, identidad anónima/ajena, granularidad de permisos ni conectores en GitHub. |
| RO-003/004/014/019, V-03/04 | Parcial: Core recupera contexto de archivos; actores sintéticos recuperan revisión y nueva propuesta. No se han probado dos asistentes reales ni una nueva conversación independiente. |
| RO-005/007/010, V-05/06 | Parcial: autorización, historia, revisión y concurrencia local simuladas; CAS Git real en entorno temporal. No escritura concurrente remota de Core, política de ramas ni identidad de aprobación real. |
| RO-008/009, V-07, X-02 | Parcial: patrón, minimización de marcadores ficticios, falsos negativos, formatos no soportados, bloqueo por falta de revisión. No estimación de sensibilidad/especificidad, anonimato, corpus multilingüe ni tratamiento real. |
| RO-011/017/020, V-10, X-04 | Parcial: restauración de Core sintético y recuperación sin IA. No incidente real, copia de almacenes externos, recuperación de credenciales, migración ni retención/eliminación probada. |
| RO-018 | Regresión y experimentos locales reproducibles; no validación integral ni conformidad. |
| V-01/08/09/11/12 y X-03 | No se amplía alcance respecto a fase 3; initializer, módulos, migración, evaluación de eficiencia/usabilidad en fase correspondiente. |

**Riesgos residuales:** el controlador de prueba tiene autoridad completa; no hay autenticación, firma, persistencia protegida, revocación en proveedor, cifrado o aislamiento del proceso. Un tercero con permiso real de escritura podría saltarse el simulador; los roles deben mediarse en infraestructura. Un escáner puede omitir identificadores, incluso si un humano los revisa; las etiquetas no garantizan anonimato. El prototipo usa un conjunto fijo de recursos sintéticos, no aplica automáticamente las políticas de un manifiesto ni valida cambios científicos de Core. La aprobación crítica se consume en memoria, no en transacción distribuida. Los estados de modelo, revisión humana y timeouts son simulados. No inspeccionar datos reales ni ejecutar como control efectivo.

**Puerta de salida:** pruebas iniciales locales de permisos, seguridad y continuidad superadas dentro de su alcance sintético; el mantenedor aprobó P-010/P-011 y cerró la fase 4 dentro de ese alcance. Quedan pendientes pruebas de permisos reales y adaptación de conectores antes de uso real, matriz integral en fase 8. La fase 5 no se inicia hasta nueva instrucción del mantenedor. La validación no certifica RGPD, ética, anonimato ni integridad científica.
