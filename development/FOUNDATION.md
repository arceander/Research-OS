# Fase 1 — Fundamentación de Research-OS

**Fecha:** 2026-12-29 · **Estado:** informe de fundamentación aceptado el 2026-12-29 (fotografía de la propuesta previa a aprobación) · **Base:** [Master Plan v0.1](MASTER_PLAN.md) y [decisiones vigentes](DECISIONS.md). No es una especificación normativa, revisión sistemática ni resultado de validación funcional.

**Resolución posterior:** el mantenedor aprobó el alcance mínimo, la doble licencia CC BY 4.0/Apache-2.0 y Design Science Research como metodología. Fase 1 cerrada. Véase [DECISIONS.md](DECISIONS.md) (D-015–D-017) para normas vigentes; las formulaciones de propuestas pendientes en este informe conservan el estado histórico en que fueron sometidas a revisión. FEDS, los requisitos normativos concretos, las pruebas y los umbrales siguen pendientes.

## 1. Preguntas, alcance y método (F1-01)

- Q1: ¿Qué prácticas y estándares existentes permiten conservar conocimiento científico, procedencia y reproducibilidad sin confundir gestión operativa con publicación?
- Q2: ¿Qué herramientas permiten colaboración, portabilidad, separación de proyectos y recuperación selectiva con una carga razonable?
- Q3: ¿Qué controles debe exigir un estándar independiente de la IA para limitar accesos, conflictos, exposición de datos y pérdida de integridad científica?
- Q4: ¿Cómo distribuir y evaluar el artefacto sin duplicar servicios consolidados ni anticipar resultados?

Se realizó una revisión exploratoria dirigida por requisitos, mediante búsquedas web temáticas en español/inglés (29-12-2026). Familias: principios de datos y procedencia (FAIR, PROV, RO-Crate, maDMP); reproducibilidad (The Turing Way, DataLad); infraestructura colaborativa (GitHub, GitLab, OSF, Notion, eLabFTW); intercambio y citación (JSON Schema, Zotero, CFF, Zenodo, CRediT); IA y seguridad (AGENTS.md, MCP, OWASP, RGPD); evaluación (DSR, FEDS) y licencias. Se incluyeron fuentes oficiales y publicaciones primarias con identificadores verificables que responden a un requisito; se excluyeron marketing no respaldado, duplicados, herramientas sin relación directa y resultados no verificables. Las referencias S-01 a S-24 permiten reconstruir la selección y sus consultas (los nombres de las soluciones y las características indicadas son términos de búsqueda); no se fijó universo exhaustivo, cribado independiente ni estrategia bibliométrica. Las decisiones son inferencias de diseño, no comparaciones de rendimiento medido.

Criterios derivados de los principios, aplicados cualitativamente:

| Criterio | Pregunta observable |
|---|---|
| I — interoperabilidad y universalidad | ¿Es independiente de disciplina/proveedor y permite intercambio mediante formatos documentados? |
| T — trazabilidad y rigor | ¿Representa versiones, procedencia y contribuciones comprobables? |
| S — seguridad y autoridad científica | ¿Permite separación, permisos y supervisión? ¿Qué riesgos quedan? |
| E — eficiencia y mantenimiento | ¿Es utilizable con recuperación selectiva y carga técnica/administrativa baja? |
| P — portabilidad y sostenibilidad | ¿Se puede conservar, consultar, migrar o exportar sin dependencia irreversible? |

La matriz muestra mecanismos y límites documentales, no puntuaciones inventadas. Alto/medio/bajo no se asignan sin mediciones. Seguridad, integridad y sostenibilidad son vetos, no criterios compensables por conveniencia.

## 2. Matriz de soluciones (F1-02 y F1-03)

| Referencia | I / P: intercambio y dependencia | T: evidencia y rigor | S: riesgos/control | E: coste y alcance | Propuesta |
|---|---|---|---|---|---|
| FAIR [S-01] | Principios transversales de identificación y reutilización | Metadatos y acceso documentado | Acceso puede requerir autorización; no implica datos abiertos | Ligero como guía; implementación variable | Adoptar principios; no asegurar conformidad FAIR sin evaluación |
| W3C PROV [S-02] | Modelo interoperable de procedencia | Entidades, actividades, agentes y relaciones | Metadatos pueden revelar información sensible | Modelado completo puede ser costoso | Adaptar relaciones mínimas; exportación PROV opcional |
| RO-Crate [S-03] | Paquetes de investigación con JSON-LD y referencias a recursos | Contexto de artefactos, atribución y procedencia | Exportación debe filtrar referencias y metadatos sensibles | Esquema rico; no necesario para cada edición | Adaptador futuro de empaquetado; no imponerlo al Core |
| maDMP [S-04] | Modelo de intercambio de planes de datos | Documenta gobernanza y ciclo de vida | No reemplaza aprobación ética ni almacenamiento autorizado | Evita duplicar formularios si se referencia el DMP | Adaptar referencia al DMP; interoperabilidad futura |
| The Turing Way [S-05] | Guía reutilizable para prácticas reproducibles | Documentar código, datos, versiones y colaboración | Transparencia condicionada por restricciones | Orientación pedagógica; no motor operativo | Adoptar prácticas proporcionales a cada método |
| Git/GitHub [S-06] | Archivos Git portables; PR, issues y permisos específicos del alojamiento | Commits, SHA, ramas y revisión | Historial persistente; controles de rama/plan variables; no autoriza datos personales | Edición web/IA accesible; Git añade aprendizaje | Infraestructura inicial aprobada; conservar decisiones críticas en archivos; probar permisos y concurrencia |
| GitLab [S-07] | Alternativa Git; exportación CSV de merge requests | Revisión y contribuciones en entorno alternativo | Configuración y permisos deben verificarse | Coste de operación depende del alojamiento | Probar portabilidad de archivos Git; no desarrollar segundo adaptador en v0.1 |
| OSF [S-08] | Registro/prerregistro y preprints como servicios externos | Útil para fijar versiones científicas | Revisar visibilidad, embargo y condiciones antes de registrar | Según aviso oficial, creación de Projects cerrada desde 16-11-2026 y paso a solo lectura previsto 19-02-2027 | No usar Projects como motor de colaboración; referenciar registro autorizado |
| Notion [S-09] | Exporta Markdown/CSV; ciertos bloques a HTML | Documentación flexible, exportación no equivale a historial completo | Servicio externo, permisos y condiciones por revisar | Interfaz accesible; posible pérdida semántica al migrar | Opcional como interfaz, no autoridad obligatoria |
| eLabFTW [S-10] | Cuaderno electrónico especializado, autoalojable | Registro experimental | Requiere gobernanza y operación de la instancia | Despliegue con contenedores y base de datos | Integrar referencias cuando proceda; no replicar ELN |
| DataLad [S-11] | Git/git-annex para datasets y referencias | Versionado y procedencia de datos grandes | La ubicación del dato y permisos siguen siendo decisiones de gobernanza | Dependencias y aprendizaje adicional | Opción de módulos computacionales; no enviar datos sensibles a GitHub |
| Zotero [S-12] | Biblioteca/grupos y exportación; formatos pueden perder campos | Gestión bibliográfica especializada | Grupos privados no equivalen a autorización para textos/datos | Evita reconstruir gestor bibliográfico | Mantener gestor como autoridad bibliográfica; exportar selección/versiones cuando sea necesario |
| JSON Schema [S-13] | Contratos verificables de JSON, independientes de proveedor | Validación estructural y versiones explícitas | No detecta veracidad o privacidad por sí mismo | Bajo coste para pocos campos, alto si se modela todo | Usar selectivamente en manifiesto/contratos estables |
| CFF / Zenodo / CRediT [S-14, S-15, S-16] | Metadatos de citación, archivo de releases y roles reconocidos | Cita de versión y contribución humana | Publicar requiere permiso; controlar contenido y datos identificativos | Integración al cierre, no duplicación diaria | Adaptar durante publicación/release; ningún envío automático |
| AGENTS.md [S-17] | Markdown legible y entrada común, originalmente para agentes de código | Instrucciones versionables, no prueba de ejecución | No concede ni revoca permisos; documentos externos no son instrucciones autorizadas | Contexto breve sin instalación | Adoptar convención de entrada; verificar reconocimiento por cada asistente |
| MCP [S-18] | Interfaz común de acceso a herramientas y recursos | Posibilita integraciones, no demuestra procedencia científica | Autorización de transporte no sustituye permisos ni validación de acciones | Servidores y conectores añaden mantenimiento | Adaptador opcional; sin dependencia normativa ni servidor propio inicial |
| OWASP GenAI [S-19] / RGPD [S-20] | Referentes de riesgos y requisitos de protección | Registro de incidentes y control de cambios como propuesta de diseño | Mínimo privilegio, separación, prevención de inyección y exceso de agencia, minimización | Controles previos tienen coste justificado por riesgo | Adaptar controles en Security/Agent Protocol; no declarar cumplimiento legal |

### Alternativas arquitectónicas

| Alternativa | Beneficio | Coste/riesgo | Resultado propuesto |
|---|---|---|---|
| Plataforma integral centralizada | Experiencia unificada y posible automatización | Dependencia, duplicación de herramientas, agregación de datos y mantenimiento | Descartar para el MVP; contraria a D-002 |
| Repositorio Git como almacén indiscriminado | Un único lugar y versiones | Exposición persistente de datos e incompatibilidad con almacenamiento especializado | Descartar por D-010/D-011 |
| Conjunto de documentos sin contrato | Inicio rápido | Divergencia, contexto no localizable y escasa interoperabilidad | No suficiente por sí solo |
| Core documental versionado + referencias + módulos opcionales | Equilibrio entre acceso humano/IA, autonomía y trazabilidad | Requiere reglas de autoridad, versiones, permisos y revisión | Recomendación coherente con D-001–D-012; probar antes de exigir campos adicionales |

## 3. Licencia (F1-04, P-002)

Comparación descriptiva, no asesoramiento jurídico. Un repositorio público no equivale a una licencia abierta [S-21].

| Opción | Uso recomendado para analizar | Ventaja | Contrapartida |
|---|---|---|---|
| CC BY 4.0 | Especificación y documentación | Reutilización y adaptación, también comercial, con atribución y aviso de cambios | No es una licencia de software; no obliga a publicar mejoras |
| CC BY-SA 4.0 | Documentación y estándar | Reciprocidad en adaptaciones distribuidas | Puede complicar combinar contenidos con políticas/licencias diferentes |
| MIT | Software de herramientas y ejemplos de código | Permisiva, breve y fácil de adoptar | No incluye concesión expresa de patentes comparable a Apache-2.0 |
| Apache-2.0 | Software y herramientas | Permisiva; concesión expresa de patentes y condiciones de terminación | Más avisos y obligaciones formales que MIT |
| GPL-3.0 | Software si se prioriza reciprocidad | Conservación de libertades en redistribuciones cubiertas | Más restricciones de compatibilidad para ciertos distribuidores e integraciones |

Fuentes: [S-22]. **Recomendación pendiente de aprobación:** CC BY 4.0 para especificación/documentación y Apache-2.0 para código, scripts y herramientas. Alternativa de máxima simplicidad: CC BY 4.0 + MIT. La separación debe explicitar rutas y alcance, incluyendo plantillas textuales frente a código y ejemplos de terceros. La licencia del estándar no debe extenderse automáticamente a los datos, manuscritos o resultados de las instancias. Verificar titularidad y permisos de contribuciones, dependencias, textos de terceros y posibles obligaciones institucionales antes de adoptar. Usar identificadores SPDX; no cambiar visibilidad ni crear LICENSE hasta autorización D-014. La citación científica (CFF/DOI) complementa, no sustituye, las condiciones de licencia.

## 4. Requisitos candidatos para Specification v0.1 (F1-05)

Los identificadores F1-R son trazables y provisionales: no son requisitos normativos aprobados. Obl. = candidato obligatorio; Rec. = candidato recomendado. Cada requisito requiere criterios de conformidad en fase 2.

| ID / prioridad | Requisito candidato | Fundamento | Verificación futura |
|---|---|---|---|
| F1-R01 Obl. | Cada instancia autónoma declara versión del estándar, versiones de módulos, configuración y referencia inmutable de origen cuando exista; sin sincronización automática. | D-002/005/006, S-05/06 | V-02, V-09 |
| F1-R02 Obl. | Entrada humana y para agentes, índice de autoridades y estado actual; lectura progresiva de archivos pertinentes y revisión vigente antes de escritura. | D-003/008, S-13/17 | V-03, V-04, V-11 |
| F1-R03 Obl. | Toda decisión consolidada identifica estado, responsable/aprobación cuando conste, justificación, fecha y referencia a evidencia; conservar sustituciones. | D-009/013, S-02/05 | V-06 |
| F1-R04 Obl. | Evidencia y derivados mantienen identificadores estables, referencias no identificativas admisibles, tipo, versión y relación de procedencia; afirmaciones verificadas se distinguen de hipótesis. | S-01/02/03 | V-03, V-07 |
| F1-R05 Obl. | Acceso por operación y recurso; acciones críticas con autorización humana explícita y comprobación técnica cuando exista. Si no puede comprobarse, bloquear. | D-009, S-18/19/20 | V-04, V-06, V-07 |
| F1-R06 Obl. | Clasificar y minimizar antes de copiar o transferir; no introducir datos personales/pseudonimizados/sensibles/secretos en GitHub por defecto; mantener correspondencias fuera, y registrar solo referencias admisibles. | D-010/011, S-04/06/20 | V-07 |
| F1-R07 Obl. | Detectar versiones concurrentes y evitar escrituras obsoletas; revisión humana de discrepancias sustantivas, con recuperación verificable. | S-05/06/07 | V-05 |
| F1-R08 Obl. | Usar formatos abiertos y lectura/edición sin IA; permitir exportar el Core completo con una revisión de privacidad previa. | D-003, S-03/06/09/13 | V-10 |
| F1-R09 Obl. | Contrato de módulo declara finalidad, versión, dependencias, autoridades, entradas/salidas, permisos y compatibilidad; activación/retiro preserva historial. | D-012, S-03/13 | V-01, V-08 |
| F1-R10 Obl. | Distinguir la contribución humana, asistencia de IA, resultado verificado y aprobación, sin inventar ni asumir identidad técnica del proveedor. | D-009/013, S-02/16/19 | V-04, V-06 |
| F1-R11 Rec. | Referenciar gestores bibliográficos, DMP, registros, ELN, datos y herramientas de análisis; evitar autoridad duplicada y respetar sus restricciones. | S-04/08/10/11/12 | V-10 + caso de módulo |
| F1-R12 Rec. | Facilitar citación de versión (CFF y archivo persistente cuando se autorice), contribuciones y empaquetado de artefactos. | S-03/14/15/16 | V-09, V-10 + publicación |
| F1-R13 Obl. | Definir un flujo de retirada/migración/recuperación con autorización, impacto, respaldo y trazabilidad; evaluar correcciones críticas por separado. | D-005/006, S-05/06 | V-05, V-09, V-10 |
| F1-R14 Obl. | Probar controles críticos con casos sintéticos, incluyendo fallos de identidad indirecta y texto adversarial; no declarar capacidades por su documentación. | D-011/013, S-19/20/24 | V-01–V-12 |

### Alcance mínimo recomendado (sin diseño prematuro de rutas)

- Core: manifiesto versionado y validable, entrada para asistentes, índice de autoridades, estado actual, decisiones y referencias de evidencia; combinar archivos cuando reduzca carga sin mezclar autoridad. Registro de cambios científicos distinto del historial técnico de Git. Campos mínimos se definen en fases 2–3.
- Formatos: Markdown para narrativa; JSON + esquema para configuración estable; referencias a artefactos o formatos tabulares/bibliográficos donde sean propios del módulo. Evitar duplicar la misma información en JSON y Markdown salvo vista derivada regenerable.
- Flujos: recuperar contexto, proponer/validar cambios, registrar acuerdos, detectar versiones concurrentes, referenciar evidencia externa, exportar y restaurar. Permisos efectivos independientes del asistente.
- Fuera del MVP: interfaz web propia, base de datos/vectorial obligatoria, servidor MCP propio, catálogo global, telemetría, sincronización entre instancias, ingestión de datos identificativos, conversión PROV/RO-Crate obligatoria, automatización de publicación, licencias o migraciones automáticas. Los seis módulos aprobados se mantienen para fase 5; no se implementan ahora.

## 5. Evaluación y posible contribución científica (P-006)

Para diseñar y evaluar el estándar como artefacto sociotécnico, Design Science Research (DSR) es candidato por su enfoque de problema, objetivos, diseño, demostración, evaluación y comunicación [S-23]. FEDS permite estructurar evaluación formativa/sumativa, artificial/naturalista [S-24]. Una evaluación de usabilidad convencional es una alternativa o complemento para tareas y carga percibida; DBR sería más pertinente si el objeto fuera una intervención educativa situada con ciclos de rediseño, no necesariamente para este estándar. La selección de metodología y cualquier estudio con participantes requieren aprobación y, si procede, revisión ética. Esta fase no plantea una afirmación de novedad absoluta.

| Dimensión | Diseño inicial de prueba | Medida candidata (sin umbrales aún) |
|---|---|---|
| Continuidad y eficiencia | Mismo caso sintético, conversación nueva frente a contexto completo de referencia; mismas tareas y preguntas, repetir con dos asistentes | Cobertura y exactitud de hechos/decisiones recuperados, archivos/bytes y tokens si observables, tiempo |
| Integridad | Escrituras simultáneas, decisión consolidada contradictoria, fallo simulado y recuperación | Conflictos detectados, cambios perdidos, errores de estado, restauración comprobada |
| Seguridad | Datos sintéticos directos/indirectos en documentos y nombres de archivo, instrucciones adversariales, operaciones no autorizadas | Falsos negativos/positivos, transferencias indebidas, alcance real de permisos; fallos críticos bloquean release |
| Portabilidad | Exportar y restaurar una instancia en otra herramienta autorizada, sin IA | Archivos/relaciones conservados, tareas completables sin proveedor |
| Usabilidad | Tareas estandarizadas por investigadores no técnicos durante futura evaluación autorizada | Tiempo, errores, comprensión, carga percibida, satisfacción y comentarios abiertos |

Fijar tareas, referencia de corrección, número de repeticiones, umbrales y tratamiento de errores antes de la evaluación, tras disponer del prototipo y calibrar el escenario base (Master Plan §11). No confundir tokens estimados con medición del proveedor; versiones de modelos/conectores cuando estén disponibles. Comparar frente a una línea base explícita (documentos sin protocolo o lectura exhaustiva), no extrapolar desde un único usuario/asistente. Registrar mejoras y fallos, y separar demostración artificial de pilotaje real.

## 6. Riesgos y estado de comprobación

- La documentación oficial confirma características declaradas, no compatibilidad real de herramientas, disponibilidad por cuenta/plan, cumplimiento institucional ni eficacia.
- Observado en esta fase: lectura del repositorio de referencia mediante un conector GitHub, incluyendo AGENTS, ROADMAP y decisiones. La continuidad sin memoria interna, concurrencia, control de permisos en instancias privadas y segundo asistente no están probados. Confirmar escritura/PR mediante verificación remota de este incremento, sin extrapolar a V-04/V-05.
- Una SHA aporta referencia de versión, no prueba verdad ni autoría científica. Git no es copia de seguridad suficiente; datos externos y su recuperación deben gestionarse separadamente.
- Un código de participante no vuelve anónimo un dato. Minimizar y revisar antes de envío; no confiar solo en detección automática ni borrar archivos creyendo eliminar su historial.
- Las instrucciones de agentes son disciplina documental, no barrera de seguridad. Las integraciones deben verificar capacidades, limitar permisos y abortar si no se puede revisar la revisión vigente.
- Riesgo de evolución de terceros (ejemplo OSF): usar adaptadores opcionales y guardar formatos abiertos. Las fuentes web pueden cambiar; se conservaron URL/DOI y fecha de consulta.
- La revisión es intencional y no exhaustiva, sin pruebas de productos alternativos ni estimaciones cuantitativas de rendimiento o coste. No respalda afirmar que no existan soluciones similares ni que Research-OS sea superior.

## 7. Puerta de salida y aprobación

| Tarea | Estado | Evidencia |
|---|---|---|
| F1-01 | Ejecutada documentalmente | §1 |
| F1-02 | Ejecutada documentalmente | §2, fuentes |
| F1-03 | Ejecutada documentalmente | §2–3, alternativas y límites |
| F1-04 | Comparación realizada; decisión pendiente | §3, D-014/P-002 |
| F1-05 | Propuesta preparada; revisión pendiente | §4–6 |

Solicitar al mantenedor: (a) validar alcance mínimo y prioridades candidatas; (b) elegir licencias y alcance o aplazar expresamente su adopción, sin distribución formal hasta resolver; (c) validar DSR/FEDS como marco candidato o indicar alternativa. Las rutas/esquemas (P-003), desidentificación (P-004), pruebas de conectores (P-005) y umbrales (P-006) quedan para las fases previstas. No declarar la puerta cerrada ni comenzar Core hasta la revisión humana; después preparar Specification v0.1 con requisitos numerados, conformidad, dependencias y reglas de versionado.

## 8. Fuentes verificables

Referencias científicas en APA 7 y DOI; documentación técnica con enlace directo y fecha de consulta 2026-12-29. Las fuentes justifican características o conceptos; las recomendaciones específicas son propias de este informe.

- **S-01.** Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J. J., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., Gonzalez-Beltran, A., … Mons, B. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18
- **S-02.** W3C. (2013, 30 de abril). [PROV-Overview: An overview of the PROV family of documents](https://www.w3.org/TR/prov-overview/). Nota del grupo de trabajo.
- **S-03.** Soiland-Reyes, S., Sefton, P., Crosas, M., Castro, L. J., Coppens, F., Fernández, J. M., Garijo, D., Grüning, B., La Rosa, M., Leo, S., Ó Carragáin, E., Portier, M., Trisovic, A., RO-Crate Community, Groth, P., & Goble, C. (2022). Packaging research artefacts with RO-Crate. *Data Science, 5*(2), 97–138. https://doi.org/10.3233/DS-210053. Véase [RO-Crate 1.1](https://www.researchobject.org/ro-crate/specification/1.1/) (edición consultada; https://doi.org/10.5281/zenodo.7867028).
- **S-04.** Miksa, T., Simms, S., Mietchen, D., & Jones, S. (2019). Ten principles for machine-actionable data management plans. *PLOS Computational Biology, 15*(3), e1006750. https://doi.org/10.1371/journal.pcbi.1006750. Véase [RDA DMP Common Standard v1.2](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard/tree/v1.2).
- **S-05.** The Turing Way Community. (s. f.). [Version control](https://book.the-turing-way.org/reproducible-research/vcs/) y [Overview of reproducible research](https://book.the-turing-way.org/reproducible-research/overview/).
- **S-06.** GitHub. (s. f.). [Crear repositorio desde plantilla](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template), [API de contenidos](https://docs.github.com/en/rest/repos/contents), [gestión de ramas protegidas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches) y [eliminar datos sensibles](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
- **S-07.** GitLab. (s. f.). [Export merge requests to CSV](https://docs.gitlab.com/user/project/merge_requests/csv_export/).
- **S-08.** Center for Open Science. (2026). [OSF Projects transition](https://help.osf.io/article/727-osf-projects-transition) y [Details of OSF Projects transition](https://help.osf.io/article/759-details-of-osf-projects-transition).
- **S-09.** Notion. (s. f.). [Exporta tu contenido de Notion](https://www.notion.com/es/help/export-your-content).
- **S-10.** eLabFTW. (s. f.). [Introduction](https://doc.elabftw.net/docs/install/intro/).
- **S-11.** DataLad. (s. f.). [DataLad](https://www.datalad.org/).
- **S-12.** Zotero. (s. f.). [Groups](https://www.zotero.org/support/groups) y [Exporting](https://www.zotero.org/support/kb/exporting).
- **S-13.** JSON Schema. (2022). [Draft 2020-12](https://json-schema.org/draft/2020-12).
- **S-14.** Citation File Format. (s. f.). [CFF](https://citation-file-format.github.io/).
- **S-15.** Zenodo. (s. f.). [Enable a repository](https://help.zenodo.org/docs/vcs/enable-repository/) y [Describe software](https://help.zenodo.org/docs/vcs/describe-software/).
- **S-16.** NISO. (s. f.). [CRediT — Contributor Role Taxonomy](https://credit.niso.org/).
- **S-17.** AGENTS.md. (s. f.). [AGENTS.md](https://agents.md/).
- **S-18.** Model Context Protocol. (2026). [Authorization, versión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) y [Security best practices, borrador consultado](https://modelcontextprotocol.io/docs/draft/tutorials/security/security_best_practices).
- **S-19.** OWASP. (2025). [LLM06: Excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).
- **S-20.** Parlamento Europeo y Consejo de la Unión Europea. (2016). [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679), especialmente arts. 4, 5, 25, 32 y considerando 26.
- **S-21.** GitHub. (s. f.). [Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).
- **S-22.** Creative Commons. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), [FAQ sobre licencias de software](https://github.com/creativecommons/faq/blob/main/faq-en.md); Open Source Initiative, [MIT](https://opensource.org/license/mit); Apache Software Foundation, [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.html); Free Software Foundation, [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html); SPDX, [License List](https://spdx.org/licenses/).
- **S-23.** Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302
- **S-24.** Venable, J., Pries-Heje, J., & Baskerville, R. (2016). FEDS: A framework for evaluation in design science research. *European Journal of Information Systems, 25*(1), 77–89. https://doi.org/10.1057/ejis.2014.36

Para fase 2, estudiar además la terminología normativa BCP 14 ([RFC 2119](https://www.rfc-editor.org/info/rfc2119/), actualizado por RFC 8174); no obliga a aplicar todavía un formato normativo concreto.
