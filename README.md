# Research-OS

Estándar universal, modular e interoperable para la gestión del conocimiento, la colaboración científica y la investigación asistida por IA.

Research-OS busca proporcionar memoria persistente y versionada, independiente de conversaciones y asistentes concretos. Su primera implementación de referencia se desarrollará sobre GitHub para investigadores individuales y pequeños equipos científicos, con posibilidades de adaptación a otras disciplinas, metodologías e infraestructuras.

## Estado

**En desarrollo.** Existe una base documental aprobada (Master Plan v0.1). Consulta la [hoja de ruta](ROADMAP.md) para el estado vigente; la fundamentación comparativa y la especificación v0.1 están aprobadas; existe un prototipo Core sintético con pruebas locales y aprobación del mantenedor; los protocolos de seguridad y agentes están aprobados por el mantenedor en el alcance sintético probado. La fase 5 está aprobada por el mantenedor: perfil y seis módulos con pruebas locales en alcance sintético. La fase 6 (Template) está aprobada por el mantenedor en alcance sintético; permite empaquetado local autónomo y cuenta con pruebas superadas. La fase 7 (Initializer) está aprobada por el mantenedor en alcance sintético local; la fase 8 (validación integral) está en revisión, sin aprobar y con un fallo crítico abierto. Todavía no existe una release funcional, una plantilla autorizada para investigaciones reales ni una validación de interoperabilidad.

## Arquitectura

- **Research-OS Core:** componentes mínimos comunes.
- **Research-OS Modules:** extensiones opcionales y combinables.
- **Research-OS Custom:** adaptaciones específicas compatibles con el estándar.

Este repositorio contiene el desarrollo del estándar y herramientas relacionadas, no investigaciones reales. Cada investigación tendrá un repositorio o entorno independiente, con una versión del estándar fijada y permisos propios. No hay un catálogo central de usuarios o investigaciones.

La implementación inicial empleará formatos abiertos, recuperación selectiva del contexto, supervisión humana y mínima carga administrativa. El estándar será independiente de un proveedor concreto de IA.

## Documentación de entrada

| Documento | Función |
|---|---|
| [Master Plan v0.1](development/MASTER_PLAN.md) | Línea base aprobada: propósito, principios, arquitectura, alcance, requisitos, entregables, fases y criterios de validación. |
| [Decisiones](development/DECISIONS.md) | Registro autorizado de decisiones de diseño y cuestiones pendientes. |
| [Hoja de ruta](ROADMAP.md) | Estado actual, hitos y próximo trabajo. |
| [Fundamentación](development/FOUNDATION.md) | Revisión comparativa, base de requisitos y propuestas de evaluación aprobadas en cuanto a alcance y metodología. |
| [Specification v0.1](specification/SPECIFICATION.md) | Requisitos, contratos lógicos y conformidad aprobados (0.1.0). |
| [Core v0.1](core/README.md) | Prototipo documental, esquema, caso sintético y pruebas locales; aprobado como prototipo. |
| [Security Protocol v0.1](protocols/SECURITY_PROTOCOL.md) | Política de clasificación/admisión, acceso, desidentificación, incidentes y recuperación; aprobado (D-020). |
| [Agent Protocol v0.1](protocols/AGENT_PROTOCOL.md) | Autorizaciones, recuperación selectiva, concurrencia, contribución y traspaso; aprobado (D-021). |
| [Pruebas de protocolos](development/PROTOCOL_TEST_REPORT.md) | Evidencia local y límites; no son permisos efectivos de GitHub ni evaluación de IA. |
| [Modules v0.1](modules/README.md) | Contrato común y seis módulos aprobados en alcance sintético; [pruebas locales](development/MODULE_TEST_REPORT.md). |
| [Template v0.1](template/README.md) | Empaquetado autónomo sintético, creación, versiones congeladas y exportación; [pruebas locales](development/TEMPLATE_TEST_REPORT.md). Aprobada en alcance sintético (D-024/D-025). |
| [Initializer v0.1](initializer/README.md) | Entrevista adaptativa, configuración revisable y generación local sintética; [guía conversacional](initializer/INTERVIEW.md) y [pruebas locales](development/INITIALIZER_TEST_REPORT.md). Aprobado en alcance sintético (D-026/D-027). |
| [Validation Protocol v0.1](validation/VALIDATION_PROTOCOL.md) | Matriz y criterios de la fase 8; [informe](development/VALIDATION_REPORT.md). Candidatos, sin aprobar. |
| [AGENTS.md](AGENTS.md) | Instrucciones operativas para quienes desarrollen el estándar con asistencia de IA. |
| [Historial de cambios](CHANGELOG.md) | Evolución documental y futuras releases. |

## Colaboración y seguridad

Utilizar información sintética en ejemplos y pruebas. No incorporar datos personales, pseudonimizados, sensibles, secretos ni referencias a investigaciones privadas. No confundir acceso público con autorización de tratamiento de datos ni con concesión de licencia.

**Licencias:** CC BY 4.0 para documentación/especificaciones originales; Apache-2.0 para software, scripts y herramientas originales. Consulta [LICENSE](LICENSE) para alcance y exclusiones.

El idioma de desarrollo inicial es el español; está prevista una traducción al inglés tras las primeras pruebas funcionales.
