# Research-OS — Registro de decisiones

**Línea base:** 2026-12-29 · Master Plan v0.1.

Este archivo es el registro vigente. Las decisiones D-001 a D-014 fueron consensuadas y aprobadas por el mantenedor el 29 de diciembre de 2026. La licencia concreta (D-014) permanece pendiente. El Master Plan conserva la fotografía de aprobación. D-011 aprueba investigar y diseñar el requisito, no afirma una capacidad de desidentificación ya desarrollada.

| ID | Decisión | Estado |
|---|---|---|
| D-001 | Un repositorio público central contiene exclusivamente el estándar, sus herramientas, documentación y ejemplos sintéticos. | Aprobada. |
| D-002 | Cada investigación se desarrolla en un repositorio independiente, sin catálogo obligatorio ni sincronización con el estándar. | Aprobada. |
| D-003 | GitHub es la infraestructura de referencia inicial; los formatos y protocolos serán portables y agnósticos respecto del proveedor de IA. | Aprobada. |
| D-004 | Investigadores individuales y pequeños equipos son la audiencia inicial, con diseño universal. | Aprobada. |
| D-005 | La versión del estándar utilizada se declara al inicializar cada instancia y se conserva durante toda la investigación por defecto. No hay migraciones automáticas. | Aprobada. |
| D-006 | La migración voluntaria es excepcional: requiere decisión humana, revisión de impacto, copia de seguridad, trazabilidad y registro de las versiones anterior y posterior. | Aprobada. |
| D-007 | Desarrollo en español; traducción al inglés tras la primera prueba funcional. | Aprobada. |
| D-008 | Desarrollo incremental, modular y con validación en cada fase; evitar sobreingeniería. | Aprobada. |
| D-009 | Asistentes con autonomía operativa limitada por permisos explícitos; decisiones científicas consolidadas, acciones destructivas, publicación y cambios de acceso requieren aprobación humana. | Aprobada. |
| D-010 | Instancias privadas por defecto; no almacenar en GitHub datos personales, pseudonimizados, sensibles ni secretos por defecto. | Aprobada. |
| D-011 | Incorporar una capacidad de minimización, detección y desidentificación de evidencias, con control humano y evaluación futura. | Aprobada. |
| D-012 | Desarrollar inicialmente módulos de literatura, diseño, investigación cuantitativa, cualitativa, mixta y publicación. | Aprobada. |
| D-013 | Documentar el diseño y los resultados de validación para una eventual publicación científica. | Aprobada. |
| D-014 | Licencia abierta como orientación; la elección concreta se realizará antes de distribuir formalmente el estándar. | Orientación aprobada; licencia pendiente. |

## Decisiones pendientes de la fase de fundamentación y diseño

| ID | Cuestión | Estado / momento |
|---|---|---|
| P-001 | Identificar soluciones y estándares de referencia y sus criterios de comparación. | Revisión documental preparada; aprobación pendiente (Fase 1). |
| P-002 | Seleccionar licencia para documentación y herramientas. | Opciones comparadas; pendiente de aprobación (Fase 1–2). |
| P-003 | Determinar contratos, rutas, esquemas e identificadores del Core y módulos. | Pendiente; Fase 2–3. |
| P-004 | Definir mecanismos de desidentificación, verificación humana y controles preventivos. | Pendiente; Fase 2, 4 y 8. |
| P-005 | Comprobar interoperabilidad, concurrencia, autonomía y límites de conectores. | Revisión documental y lectura por un conector realizadas; pruebas de concurrencia, permisos e interoperabilidad pendientes (Fases 4 y 8). |
| P-006 | Determinar enfoque de evaluación científica y criterios cuantitativos de éxito. | DSR/FEDS y medidas candidatas propuestas; metodología y umbrales pendientes de aprobación (Fases 1, 8 y 10). |

## Propuestas de fundamentación (2026-12-29)

[FOUNDATION.md](FOUNDATION.md) registra la justificación, alternativas, consecuencias y fuentes de las siguientes propuestas; ninguna modifica una decisión D aprobada ni constituye licencia o requisito normativo:

| ID | Propuesta | Estado |
|---|---|---|
| P-007 | Validar Core documental mínimo, integración por referencias y los 14 requisitos candidatos F1-R01–F1-R14; mantener las herramientas especializadas y los adaptadores avanzados fuera del MVP. | Pendiente de revisión humana; fundamentación §4. |

P-002: recomendación CC BY 4.0 para especificación/documentación y Apache-2.0 para software; alternativa MIT para software. Pendiente de elección, revisión de titularidad y delimitación de alcance. P-006: DSR y FEDS son candidatos, no metodología aprobada; pruebas sintéticas antes de cualquier pilotaje real.

## Procedimiento de evolución

Para una nueva decisión, registrar ID, fecha, propuesta, alternativas y justificación, efectos, estado, aprobador cuando conste, referencia a evidencia y decisión que sustituye si procede. Conservar decisiones anteriores como sustituidas en lugar de borrarlas. No marcar aprobación ni validación sin evidencia. Las decisiones históricas no se modifican silenciosamente.

Si un cambio afecta al alcance fundacional, requiere aprobación y revisión de los documentos relacionados. Las decisiones meramente operativas y reversibles se documentan cuando aporten trazabilidad. No registrar información privada en este repositorio público.
