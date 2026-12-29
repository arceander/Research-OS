# Research-OS — Hoja de ruta

**Actualizado:** 2026-12-29  
**Línea base:** Master Plan v0.1 aprobado.  
**Release del estándar:** ninguna.  
**Fase activa:** 1 — fundamentación, revisión del mantenedor pendiente.

La tabla es la vista operativa de la secuencia aprobada en [Master Plan §10](development/MASTER_PLAN.md#10-hoja-de-ruta-y-criterios-de-salida). El estado cambia cuando haya evidencia del trabajo realizado; los criterios de salida del plan no se rebajan unilateralmente.

| Fase | Entregable | Estado |
|---|---|---|
| 0. Planificación | Plan, decisiones y estructura documental | Completada |
| 1. Fundamentación | Análisis de soluciones y matriz comparativa | Entregable preparado; revisión pendiente |
| 2. Especificación | Specification v0.1 | Pendiente |
| 3. Core | Core v0.1 | Pendiente |
| 4. Protocolos | Agent y Security Protocol | Pendiente |
| 5. Módulos | Contrato y seis módulos iniciales | Pendiente |
| 6. Template | Plantilla autónoma | Pendiente |
| 7. Inicialización | Initializer adaptativo | Pendiente |
| 8. Validación | Matriz de pruebas e informe | Pendiente |
| 9. Consolidación | Primera release estable y traducción | Pendiente |
| 10. Pilotaje | Evaluación en investigaciones reales | Pendiente |

## Fase 1: fundamentación — entregables preparados

- F1-01 — Preguntas, categorías y criterios comparativos definidos ([Fundamentación §1](development/FOUNDATION.md#1-preguntas-alcance-y-método-f1-01)).
- F1-02 — Estándares y herramientas identificados con fuentes primarias y DOI cuando proceden.
- F1-03 — Matriz comparativa y alternativas arquitectónicas documentadas.
- F1-04 — Licencias comparadas; elección del mantenedor pendiente (D-014/P-002).
- F1-05 — 14 requisitos candidatos, alcance mínimo y enfoque de evaluación documentados; pendientes de revisión.

**Puerta de salida:** revisión comparativa documentada, supuestos y limitaciones explícitos, alcance mínimo y propuestas de requisitos suficientemente fundamentados. No iniciar la implementación del Core sin definir antes su contrato. No fijar fechas ni presuponer resultados de la revisión.

## Próximo paso

Revisar [FOUNDATION.md](development/FOUNDATION.md), validar las propuestas de alcance y requisitos y resolver o aplazar expresamente la licencia y el enfoque de evaluación. Tras superar la puerta de salida de fase 1, iniciar fase 2: redactar Specification v0.1, requisitos normativos numerados, conformidad, dependencias, compatibilidad y versionado. No se inicia todavía Core.

## Acuerdos y cuestiones

Consultar [DECISIONS.md](development/DECISIONS.md) para decisiones vigentes. La desidentificación asistida es un requisito de seguridad a estudiar, no una capacidad implementada. No existen todavía pruebas funcionales, módulos, skills ni automatizaciones.
