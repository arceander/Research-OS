# Research-OS — Historial de cambios

Este registro documenta cambios relevantes del desarrollo del estándar. No representa una release funcional mientras no se haya validado y etiquetado una versión publicada.

## 2026-12-29 — Fase 8 reiniciada (candidata, no aprobada)

- PR #8 rechazada y cerrada sin merge; rama histórica intacta. Protocolo y matriz nuevos desde SHA aprobado de fase 7.
- Base 133/133 pruebas; 24/27 subcasos locales en dos ejecuciones. Correcciones versionadas autorizadas: integridad longitudinal, inventario confiable y proceso aislado de verificación; Template/Initializer `0.1.0-draft.2`, contratos sin cambio, versión anterior recuperable.
- Retest 143/143 pruebas y 26/27 subcasos repetidos sin cambiar oráculos; sigue fallido V07c. P-006 criterios aprobados; paquete externo preparado; V04/V12 y controles efectivos pendientes. No conformidad, no integración ni fase 9.

## 2026-12-29 — Initializer v0.1 aprobado

- P-016/P-017 aprobadas expresamente por el mantenedor (D-026/D-027); fase 7 cerrada en alcance sintético, con 133/133 pruebas registradas. Se conserva la versión ensayada 0.1.0-draft.1.
- Fase 8 no iniciada hasta nueva instrucción expresa. Sin datos reales, permisos, release ni conformidad global.

## 2026-12-29 — Initializer v0.1 (candidato en revisión)

- Entrevista adaptativa portable, recomendaciones separadas de selección explícita, configuración declarativa local revisable y confirmación exacta vinculada a contenido y destino; delegación al empaquetador aprobado.
- Perfil sintético, sin permisos concedidos, sin datos reales ni operaciones remotas; dos recorridos y 133/133 pruebas (19 nuevas + 114 regresiones), [informe](development/INITIALIZER_TEST_REPORT.md).
- P-016/P-017 pendientes de aprobación; fase 8 no iniciada. No se ha probado comprensión libre, usuarios ni interoperabilidad entre asistentes.

## 2026-12-29 — Template v0.1 aprobada

- P-014/P-015 aprobadas por el mantenedor (D-024/D-025); fase 6 cerrada en alcance sintético, con 114/114 pruebas registradas. Se conserva la revisión ensayada 0.1.0-draft.1 y los límites del informe.
- Fase 7 preparada como próximo hito; no iniciada hasta nueva conversación e instrucción expresa. Sin datos reales, cambios de permisos ni release.

## 2026-12-29 — Template v0.1 (candidata en revisión)

- Plantilla autónoma sintética 0.1.0-draft.1: empaquetador local, referencia aprobada congelada, verificación de huellas y versiones, guías e instrucciones de exportación/copias.
- Dos perfiles inicializables independientes (Core solo y Mixed con dependencias), 114/114 pruebas locales (13 nuevas + 101 regresiones); [informe](development/TEMPLATE_TEST_REPORT.md).
- P-014/P-015 pendientes de aprobación; fase 7 no iniciada. No repositorios reales, cambios de permisos, release ni conformidad.

## 2026-12-29 — Modules v0.1 aprobados

- P-012 y P-013 aprobadas (D-022/D-023); fase 5 cerrada dentro del alcance sintético demostrado (101/101 pruebas registradas); se conservan las versiones ensayadas y las limitaciones.
- Fase 6 preparada como siguiente hito, detenida por indicación del mantenedor hasta nueva conversación. No se inicia Template, no se cambian permisos ni se publica release.

## 2026-12-29 — Modules v0.1 (candidato en revisión)

- Contrato declarativo y perfil módulo-aware 0.1.0-draft.1, esquema JSON, seis contratos opcionales y laboratorio de registros sintéticos; Mixed depende de Quantitative y Qualitative.
- Comprobación local de compatibilidad, relaciones, autoridades y ciclo de vida, comparación de instantáneas; contexto selectivo. 101/101 pruebas (39 nuevas + 62 regresiones), [informe](development/MODULE_TEST_REPORT.md).
- P-012/P-013 pendientes de aprobación; no iniciar Template, no cambiar permisos, no datos reales, release ni conformidad.

## 2026-12-29 — Protocolos v0.1 aprobados

- P-010 y P-011 aprobadas (D-020/D-021); fase 4 cerrada dentro del alcance sintético demostrado (62/62 pruebas registradas). Se conservan identificadores de desarrollo y limitaciones.
- Fase 5 preparada como siguiente hito, detenida por indicación del mantenedor hasta nueva conversación. No se inicia trabajo de módulos, no se cambian permisos ni se publica release.

## 2026-12-29 — Protocolos v0.1 (candidatos en revisión)

- [Security Protocol](protocols/SECURITY_PROTOCOL.md) y [Agent Protocol](protocols/AGENT_PROTOCOL.md), 0.1.0-draft.1, trazados a Specification y decisiones aprobadas.
- Simulador sintético acotado y 36 pruebas nuevas más 26 anteriores superadas; CAS Git local y restauración del Core. [Informe](development/PROTOCOL_TEST_REPORT.md) distingue permisos/revisión simulados y controles locales de las pruebas remotas/evaluación de IA pendientes.
- P-010/P-011 en revisión. No cambios de permisos, visibilidad, automatizaciones, datos reales, release ni conformidad. Core físico no modificado.

## 2026-12-29 — Core v0.1 aprobado

- P-009 aprobada (D-019); fase 3 cerrada, fase 4 abierta. El perfil sintético conserva su identificador de prototipo y sus límites; no constituye release.

## 2026-12-29 — Core v0.1 (prototipo sintético en revisión)

- Materialización de los seis contratos mediante Markdown, manifiesto y registros JSON, esquema validable y un ejemplo ficticio con origen de Specification fijado por commit.
- Herramienta local de solo lectura, validación de estructura/relaciones y recuperación selectiva; 26 pruebas superadas y [evidencia](development/CORE_TEST_REPORT.md) documentada. No se ha probado seguridad, concurrencia, interoperabilidad de IA ni conformidad integral.
- Registro de P-009 y estado de fase 3; no se crea todavía un Template para investigaciones reales o release.

## 2026-12-29 — Specification v0.1 aprobada

- El mantenedor aprobó P-008 (D-018), fijando Specification 0.1.0; fase 2 cerrada y fase 3 abierta. No se publica una release funcional ni se afirma conformidad.

## 2026-12-29 — Specification v0.1 (borrador en revisión)

- Incorporación de [Specification v0.1](specification/SPECIFICATION.md), identificador 0.1.0-draft.1: 20 requisitos normativos candidatos, seis contratos lógicos, reglas de dependencias, versionado y conformidad, con trazabilidad a la fundamentación y pruebas previstas.
- Registro de P-008 y actualización de la fase 2. No se crean todavía rutas de instancia, esquemas, módulos, automatizaciones ni release funcional.

## 2026-12-29 — Fundamentación aprobada

- El mantenedor aprobó el Core mínimo, CC BY 4.0 para documentación y Apache-2.0 para software, y Design Science Research como metodología (D-015–D-017).
- Se incorporaron avisos y textos de licencia y se cerró la Fase 1; Fase 2 pendiente de ejecución. Sin release funcional ni afirmación de conformidad.

## 2026-12-29 — Fundamentación (propuesta en revisión)

- Incorporación de [FOUNDATION.md](development/FOUNDATION.md): revisión exploratoria, matriz de soluciones, alternativas arquitectónicas, licencias y requisitos candidatos con referencias verificables.
- Propuesta de 14 requisitos candidatos trazados a escenarios sintéticos y de un alcance mínimo sin dependencia obligatoria de herramientas externas avanzadas.
- Comparación de licencias y propuesta de DSR/FEDS para futura evaluación; decisiones humanas pendientes, sin licencia adoptada ni prueba de conformidad.
- Actualización del estado operativo y registro de propuestas. Fase 1 pendiente de revisión; no se inicia Specification ni Core en este incremento.

## 2026-12-29 — Inicialización documental

- Aprobación del Master Plan v0.1 y registro inicial de decisiones de diseño.
- Definición de la arquitectura de estándar central e instancias autónomas; principios de universalidad, interoperabilidad, trazabilidad, modularidad y privacidad.
- Incorporación de README, instrucciones para asistentes, hoja de ruta, plan maestro y registro de decisiones.
- Conclusión de la planificación (Fase 0); Fase 1 pendiente de ejecución.
- Requisito futuro de tratamiento seguro y desidentificación de evidencias, todavía sin implementación ni validación.
- Sin licencia de distribución adoptada, módulos, plantilla, automatizaciones, datos reales o release funcional.
