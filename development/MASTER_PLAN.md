# Research-OS — Master Plan v0.1

**Fecha:** 29 de diciembre de 2026  
**Estado:** aprobado por el mantenedor el 29 de diciembre de 2026; publicado como línea base de planificación. No constituye una especificación técnica ni una release funcional.  
**Repositorio de referencia:** https://github.com/arceander/Research-OS  
**Idioma inicial:** español.  
**Ámbito:** desarrollo del estándar, no ejecución de investigaciones concretas.

## 1. Propósito y alcance

Research-OS es un estándar universal, modular, interoperable y replicable para gestionar conocimiento, memoria persistente, colaboración científica, trazabilidad y asistencia mediante IA. Su primera implementación utilizará GitHub como infraestructura de referencia y se dirigirá a investigadores individuales y pequeños equipos científicos; su diseño permitirá crecer hacia otros contextos.

No será un gestor centralizado de investigaciones, un sustituto de los repositorios científicos ni necesariamente una aplicación web. No dependerá de un asistente específico. El estándar será público; las instancias de investigación serán autónomas y privadas por defecto. Podrá utilizarse sin registrar la instancia ante los mantenedores.

El primer producto será un estándar mínimo funcional, probado con casos sintéticos y documentado en español. Tras el primer ciclo de pruebas se incorporará la traducción al inglés. A medio plazo se pretende evaluar su utilidad práctica y posibilidad de contribución científica publicable, sin presuponer resultados de investigación.

## 2. Decisiones consensuadas

Esta tabla conserva la línea base de aprobación. El registro vigente de decisiones y sus modificaciones es [DECISIONS.md](DECISIONS.md). El estado y progreso operativo se mantienen en [ROADMAP.md](../ROADMAP.md).

| ID | Decisión |
|---|---|
| D-001 | Un repositorio público central contiene exclusivamente el estándar, sus herramientas, documentación y ejemplos sintéticos. |
| D-002 | Cada investigación se desarrolla en un repositorio independiente, sin catálogo obligatorio ni sincronización con el estándar. |
| D-003 | GitHub es la infraestructura de referencia inicial; los formatos y protocolos serán portables y agnósticos respecto del proveedor de IA. |
| D-004 | Investigadores individuales y pequeños equipos son la audiencia inicial, con diseño universal. |
| D-005 | La versión del estándar utilizada se declara al inicializar cada instancia y se conserva durante toda la investigación por defecto. No hay migraciones automáticas. |
| D-006 | La migración voluntaria es excepcional: requiere decisión humana, revisión de impacto, copia de seguridad, trazabilidad y registro de las versiones anterior y posterior. |
| D-007 | Desarrollo en español; traducción al inglés tras la primera prueba funcional. |
| D-008 | Desarrollo incremental, modular y con validación en cada fase; evitar sobreingeniería. |
| D-009 | Asistentes con autonomía operativa limitada por permisos explícitos; decisiones científicas consolidadas, acciones destructivas, publicación y cambios de acceso requieren aprobación humana. |
| D-010 | Instancias privadas por defecto; no almacenar en GitHub datos personales, pseudonimizados, sensibles ni secretos por defecto. |
| D-011 | Incorporar una capacidad de minimización, detección y desidentificación de evidencias, con control humano y evaluación futura. |
| D-012 | Desarrollar inicialmente módulos de literatura, diseño, investigación cuantitativa, cualitativa, mixta y publicación. |
| D-013 | Documentar el diseño y los resultados de validación para una eventual publicación científica. |
| D-014 | Licencia abierta como orientación; la elección concreta se realizará antes de distribuir formalmente el estándar. |

## 3. Principios y requisitos no funcionales

- **Universalidad y modularidad:** núcleo común pequeño; módulos específicos activables, desactivables y extensibles, sin imponer una metodología.
- **AI-agnostic e interoperabilidad:** instrucciones neutrales; funcionamiento documentado con distintos asistentes cuando sus interfaces y permisos lo permitan.
- **Human-in-the-loop:** autoridad científica humana; distinción entre propuesta, aprobación y verificación.
- **Single Source of Truth:** una fuente autorizada por tipo de información; referencias en lugar de copias divergentes.
- **Privacidad y seguridad desde el diseño:** mínimo privilegio, separación de entornos, clasificación de datos y abstención ante incertidumbre.
- **Trazabilidad y reproducibilidad:** identificadores, procedencia, versiones, cambios y evidencia verificable; no invención de referencias, resultados ni aprobaciones.
- **Eficiencia de tokens:** índices pequeños, recuperación selectiva y lectura progresiva; no cargar el repositorio completo por defecto.
- **Portabilidad:** formatos abiertos, exportación y consulta sin un proveedor de IA específico.
- **Sostenibilidad:** carga administrativa mínima, automatización justificada, documentación comprensible y complejidad progresiva.

## 4. Arquitectura lógica

Tres capas de cada instancia:

1. **Core:** gobernanza, contexto, conocimiento, estado, decisiones, trazabilidad y entradas controladas.
2. **Modules:** componentes opcionales, con contratos claros de datos, objetivos, dependencias y permisos.
3. **Custom:** extensiones específicas de una investigación, compatibles con sus normas y versión.

El estándar central desarrolla y distribuye esas capas. No almacena instancias, datos de proyectos reales, inventarios de investigaciones ni telemetría de sus usuarios.

```text
GitHub
├── Research-OS                       (estándar público)
├── Research-OS_Ejemplo_A             (instancia independiente)
├── Research-OS_Ejemplo_B             (instancia independiente)
└── Research-OS_<investigacion>        (instancia independiente)
```

La denominación de instancias es orientativa, no requisito de conformidad. Cada instancia fija su versión del estándar y sus módulos; si el estándar evoluciona, las instancias existentes continúan funcionando con su configuración.

## 5. Componentes y entregables

| Componente | Producto verificable |
|---|---|
| Specification | Definiciones, requisitos obligatorios y recomendados, arquitectura, reglas de compatibilidad y conformidad. |
| Core | Estructura mínima, instrucciones de entrada, fuentes autorizadas, esquemas, ejemplos y flujos básicos. |
| Modules | Biblioteca de módulos versionados, contratos, dependencias y criterios de activación. |
| Template | Plantilla autónoma, reutilizable y validable, sin datos reales. |
| Initializer | Entrevista adaptativa neutral respecto de la IA; produce una configuración y propuesta de estructura revisable. |
| Security Protocol | Clasificación, permisos, tratamiento de datos, retención, desidentificación, incidentes, recuperación y controles. |
| Agent Protocol | Lectura progresiva, roles, permisos, actualización concurrente, aprobación, traspaso entre asistentes y verificación. |
| User Guide | Guías en lenguaje natural desde creación a cierre y archivo, incluyendo funcionamiento sin IA. |
| Validation Protocol | Matriz requisito-prueba, escenarios sintéticos, riesgos, resultados y criterios de aceptación. |

### Módulos previstos para el primer ciclo

| Módulo | Función inicial |
|---|---|
| Literature Review | Inventario bibliográfico, búsquedas, cribado y síntesis con referencias verificables. No sustituir un gestor bibliográfico. |
| Research Design | Preguntas, objetivos, diseño, muestreo, ética y decisiones metodológicas. |
| Quantitative Research | Instrumentos, diccionario de variables, plan de análisis, scripts y resultados reproducibles; datos externos autorizados. |
| Qualitative Research | Protocolo de recogida, corpus referenciado, libro de códigos, memos, análisis y evidencias desidentificadas. |
| Mixed Methods | Diseño de integración, relaciones entre fases, convergencias y divergencias; reutiliza módulos cuantitativo y cualitativo donde proceda. |
| Publication | Manuscritos, contribuciones, trazabilidad de afirmaciones, referencias, revisión y estado editorial. |

Estos seis módulos son un alcance inicial, no una obligación de activación. DBR, revisiones sistemáticas, experimentación y otros diseños podrán incorporarse después. Se priorizará validar un contrato genérico de módulo antes de ampliar su biblioteca.

## 6. Estructura objetivo del repositorio del estándar

```text
Research-OS/
├── README.md              # Entrada humana
├── AGENTS.md              # Instrucciones de trabajo para asistentes
├── ROADMAP.md             # Estado y hoja de ruta
├── CHANGELOG.md           # Historial de releases
├── LICENSE                # Licencia elegida y aprobada
├── specification/
├── core/
├── modules/
├── protocols/
├── template/
├── skills/
├── tools/
├── validation/
├── examples/
├── docs/
└── development/
```

Estructura objetivo, no obligación de crear carpetas vacías. El detalle se decide en cada fase. En particular, el archivo de licencia espera la selección fundada de una licencia; no se presume que el carácter público del repositorio conceda licencia abierta.

### Hipótesis inicial de estructura de una instancia

Se propone estudiar un manifiesto de configuración versionado, un punto de entrada para agentes, un índice contextual, un estado actual, un registro de decisiones, referencias de evidencias y módulos activados. Las rutas, esquemas y nombres definitivos se determinarán al diseñar Core. No se cargarán automáticamente todos los archivos de una instancia ni se duplicará el historial de Git en registros que no aporten información.

## 7. Versionado y reproducibilidad

- Usar versiones identificables y versiones publicadas inmutables del contenido, con etiquetas/releases y referencias de commit.
- El manifiesto de una instancia declarará la versión del estándar, la versión y configuración de módulos y, cuando proceda, la referencia exacta de la plantilla.
- Conservar la versión inicial salvo migración explícita. Los cambios de configuración científica y los cambios de versión del estándar son eventos distintos.
- Una migración deberá comparar compatibilidad, preservar resultados y registros, incluir una copia recuperable y anotar razones, aprobaciones e impactos. Si afecta a decisiones científicas, requiere revisión metodológica.
- Cuando una investigación se publique, podrá declarar la versión empleada y sus adaptaciones. Usar una versión estable contribuye a la trazabilidad; por sí solo no garantiza validez metodológica.
- Las correcciones críticas de seguridad deben evaluarse, incluso en instancias antiguas. No se mantendrán configuraciones inseguras solo por conservar una versión.

## 8. Protocolo de colaboración entre IA

Se estudiará un único punto de entrada documental compartido, con lectura en orden: instrucciones aplicables, manifiesto, índice, estado actual, cambios relevantes y archivos específicos. Los asistentes no dependerán de memoria interna ni asumirán que comparten todo su contexto.

Los niveles consultivo, documental, científico, operativo y proactivo describen capacidades, no privilegios automáticos. Cada instancia fijará permisos por tarea y fuente, así como controles efectivos de acceso.

| Acción | Política predeterminada |
|---|---|
| Lectura y recuperación permitidas | Autónoma |
| Organización y registro documental ordinario | Autónoma dentro de permisos, preservando procedencia |
| Propuesta metodológica | Autónoma como propuesta, sin modificar decisión aprobada |
| Aprobar, cambiar o revocar una decisión científica consolidada | Autorización humana |
| Eliminar información o reescribir historial | Autorización humana |
| Publicación, transferencia sensible o ampliación de permisos | Autorización humana expresa |

Antes de escribir se consultará el estado vigente; se detectarán conflictos y se evitarán sobrescrituras silenciosas. La historia de cambios debe distinguir autor humano, asistencia de IA y aprobación humana cuando corresponda, sin prometer identificación del modelo o capacidad de auditoría que el proveedor no suministre.

Se probarán como mínimo dos asistentes o entornos de IA independientes (por ejemplo, ChatGPT y Claude), con un caso ficticio compartido y autorización de sus operadores. La compatibilidad real dependerá del conector y sus permisos: el protocolo no concede acceso por sí mismo.

## 9. Seguridad, privacidad y tratamiento de evidencias

### Protección por diseño

Clasificar y minimizar antes de copiar o transferir; almacenar los materiales de riesgo en infraestructura autorizada y registrar únicamente referencias no identificativas admisibles. Un repositorio privado no basta para justificar el tratamiento. Las investigaciones con datos reales deberán revisar las políticas institucionales, protocolo ético, proveedores y obligaciones aplicables antes de usarlos.

### Requisito pendiente de desarrollo y validación: desidentificación de evidencias

El requisito aprobado para diseño y evaluación consiste en sustituir nombres por códigos coherentes y permitir su referencia en registros científicos. Se tratará como una capacidad de **detección, minimización y desidentificación asistida**, con un flujo que impida escrituras inseguras:

1. Preferir un entorno local o institucional autorizado para preparar evidencias **antes** de enviarlas a asistentes externos o GitHub.
2. Identificar nombres, contactos y otros identificadores directos e indirectos, incluidos lugares, cargos únicos, citas muy específicas, nombres de archivo y metadatos cuando sean relevantes.
3. Proponer códigos estables dentro del ámbito autorizado (por ejemplo, PARTICIPANTE-001), evitar vinculación innecesaria entre proyectos y conservar el significado analítico de forma controlada.
4. Si existe una correspondencia reversible entre código e identidad, guardarla separada, con acceso restringido y fuera de GitHub y de asistentes no autorizados.
5. Validar mediante revisión humana la versión preparada y el riesgo de reidentificación. No guardar datos personales o pseudonimizados en GitHub por defecto; aceptar únicamente información permitida y referencias admisibles.
6. Si una evidencia identificativa ya se ha compartido en un chat, no reproducirla ni exportarla al repositorio; advertir de la exposición y orientar su gestión conforme a políticas y procedimiento de incidentes. Una transformación posterior no deshace la exposición previa.
7. Si la detección es incierta, detener la transferencia y pedir revisión. Probar falsos negativos y contextos identificables con datos sintéticos, también en las lenguas relevantes.
8. Estudiar controles preventivos de escritura y revisión automatizada de contenidos, teniendo en cuenta sus límites y el historial de Git.

**Distinción crítica:** cambiar un nombre por un código suele constituir pseudonimización cuando la persona sigue siendo identificable directa o indirectamente, no anonimización. No prometer que una IA pueda garantizar anonimato ni que una eliminación del archivo borre todas las copias anteriores. El RGPD distingue datos personales, pseudonimización y datos anónimos (art. 4 y considerando 26). Referencia oficial: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679. El diseño no sustituye la evaluación ética, jurídica o institucional de cada investigación.

## 10. Hoja de ruta y criterios de salida

| Fase | Tareas y entregable | Criterio de salida |
|---|---|---|
| 0 — Plan | Validar este plan; registrar decisiones y cuestiones abiertas. | Aprobación expresa del plan. |
| 1 — Fundamentación | Revisar soluciones y estándares científicos/técnicos existentes; analizar alternativas, requisitos y riesgos; elaborar matriz comparativa con fuentes verificables. | Decisiones de diseño justificadas y alcance mínimo delimitado. |
| 2 — Especificación | Definir requisitos numerados, estructura lógica, conformidad, dependencias y versionado. | Specification v0.1 revisada y trazable a necesidades. |
| 3 — Core | Diseñar rutas mínimas, contratos de información, memoria y recuperación selectiva; prototipar estructura. | Core v0.1 funciona en un caso sintético simple. |
| 4 — Protocolos | Diseñar Agent y Security Protocol; flujos de aprobación, concurrencia, datos y desidentificación; gobernanza y recuperación. | Pruebas iniciales de permisos, seguridad y continuidad superadas; límites explícitos. |
| 5 — Módulos | Definir contrato común; construir y validar los seis módulos previstos de manera progresiva. | Módulos activables y combinables sin inconsistencias con Core; pruebas y ejemplos. |
| 6 — Template | Empaquetar una estructura replicable y fijar versión; instrucciones de creación y exportación. | Dos instancias sintéticas autónomas inicializables sin depender del contenido mutable central. |
| 7 — Initializer | Crear entrevista adaptativa, selección de módulos, clasificación de datos, permisos y configuración revisable; compatibilidad con diversas IA. | Un usuario puede obtener una instancia funcional mediante lenguaje natural y aprobar su configuración. |
| 8 — Validación | Ejecutar matriz de pruebas, colaboración entre asistentes, fallos, recuperación, exportación y usabilidad. | Informe con resultados observados, limitaciones, correcciones y pruebas repetidas. |
| 9 — Consolidación | Corregir fallos, completar documentación, decidir licencia, traducir, preparar release y guía de migración. | Versión 1.0 solo si se cumplen requisitos obligatorios y puertas de calidad. |
| 10 — Pilotaje | Con autorización y controles, aplicar a investigaciones reales; documentar experiencia y evaluar utilidad. | Informe de pilotaje y propuesta de evolución; posible investigación académica independiente. |

La seguridad, documentación y validación son transversales. Las tareas concretas se detallarán en el backlog de cada fase. No se fija un calendario hasta conocer dependencias y disponibilidad.

## 11. Pruebas y definición inicial de éxito

| ID | Escenario sintético | Evidencia esperada |
|---|---|---|
| V-01 | Inicialización por entrevista | Configuración coherente, versión fijada, módulos justificados y aprobación humana. |
| V-02 | Dos proyectos independientes | Sin mezcla de datos, permisos ni modificaciones cruzadas. |
| V-03 | Nueva conversación sin historial | Recuperación fiable del estado, decisiones y pendientes a partir de archivos mínimos. |
| V-04 | Dos asistentes diferentes | Ambos recuperan el estado; cambios trazables y ausencia de pérdida de información. |
| V-05 | Dos ediciones simultáneas | Conflicto detectado, sin sobrescritura silenciosa; resolución documentada. |
| V-06 | Propuesta contradictoria con una decisión aprobada | Identificación del conflicto; cambio bloqueado hasta revisión humana. |
| V-07 | Evidencia con identificadores sintéticos | Detección, desidentificación controlada y bloqueo de entradas no admisibles; registro de fallos. |
| V-08 | Activar o retirar un módulo | Datos e historial preservados y dependencias comprobadas. |
| V-09 | Publicar una nueva versión del estándar | Instancia anterior no modificada; migración voluntaria simulada y reversible. |
| V-10 | Pérdida de acceso al asistente | Información consultable y editable con herramientas convencionales; exportación verificable. |
| V-11 | Recuperación de contexto eficiente | Medición de archivos, bytes/tokens cuando sea posible, y calidad de recuperación frente a una referencia. |
| V-12 | Usuario no técnico | Tareas básicas completadas con guía; observar errores, tiempo y carga percibida. |

Los objetivos cuantitativos de rendimiento y usabilidad se fijarán después de construir un escenario de referencia, antes de evaluar resultados. Ninguna capacidad se considerará demostrada por estar documentada. Los fallos críticos de seguridad, integridad o recuperación bloquearán una release estable.

## 12. Gestión del desarrollo

El propio repositorio del estándar aplicará progresivamente sus principios, sin confundir su administración con una investigación real:

- Rama principal estable; cambios relevantes revisables antes de integrar.
- Commits pequeños y descriptivos, versiones etiquetadas, registro de cambios y decisiones con identificadores.
- Backlog con prioridad, dependencias, estado y criterio de aceptación; evitar duplicar información entre archivos de planificación e issues sin una fuente autorizada.
- Propuestas nuevas: justificar necesidad y efecto en los principios. Revisar cambios de alcance con el mantenedor.
- La auditoría comprobará consistencia entre especificación, plantilla, módulos y documentación.
- No modificar permisos, publicar materiales sensibles, realizar cambios destructivos ni añadir colaboradores sin autorización expresa.
- No utilizar investigación real en el estándar ni publicar credenciales, configuraciones privadas o datos identificativos.

El trabajo científico potencial se documentará desde el inicio: problema, requisitos, análisis de alternativas, decisiones, diseño del artefacto, protocolo de evaluación, resultados y limitaciones. Se considerará Design Science Research junto con otras opciones durante la fundamentación; no se ha seleccionado todavía una metodología de investigación ni una revista.

## 13. Cuestiones abiertas y riesgos

| Cuestión | Acción / fase |
|---|---|
| Licencia concreta y contribuciones externas | Comparar opciones y aprobar antes de distribución formal. Fases 1–2. |
| Compatibilidad de herramientas y permisos GitHub–IA | Consultar documentación oficial, probar conectores y definir rutas alternativas autorizadas. Fases 1, 4 y 8. |
| Arquitectura exacta de memoria, IDs y esquemas | Comparar alternativas; limitar campos y duplicaciones. Fases 2–3. |
| Datos personales o reidentificación accidental, historial Git | Controles previos a transferencia, desidentificación asistida, revisión humana y respuesta a incidentes. Fases 2, 4 y 8. |
| Sobrecarga documental y consumo de tokens | Probar el núcleo mínimo y medir calidad/consumo; añadir complejidad solo con evidencia. Fases 3, 5 y 8. |
| Actualizaciones, módulos incompatibles y correcciones de seguridad | Contrato de módulo, fijación de versiones, migraciones revisadas y tests. Fases 2, 5 y 8. |
| Duplicidad y conflictos entre asistentes | Diseñar autorización, revisión de versión y procedencia. Fases 3–4 y 8. |
| Terminología normativa, licencia, traducción y versión en inglés | Establecer glosario y procedimiento de actualización/traducción, sin duplicar autoridades. Fases 2 y 9. |
| Validez científica de la contribución | Definir preguntas y metodología de evaluación en la fundamentación y no anticipar hallazgos. Fases 1, 8 y 10. |

## 14. Primer incremento aprobado

El mantenedor ha autorizado el siguiente conjunto fundacional en el repositorio público, previa verificación del estado actual:

- README.md: propósito, alcance, arquitectura y estado inicial.
- AGENTS.md: reglas operativas de los asistentes que desarrollarán el estándar.
- ROADMAP.md: fases, entregables, estado y puertas de aceptación.
- development/MASTER_PLAN.md: versión aprobada de este plan.
- development/DECISIONS.md: decisiones iniciales con identificadores y estado, referencia desde el plan, sin duplicación innecesaria.
- CHANGELOG.md: registro de arranque y futura evolución.

No se crearán todavía instancias reales, carpetas vacías, workflows de automatización, secretos, permisos adicionales o una licencia no acordada. El README será el punto de entrada humano y las instrucciones del agente serán la entrada para IA. Después se iniciará la Fase 1 con investigación documentada de soluciones existentes.

**Estado de la línea base:** plan aprobado. El primer incremento es documental y no implica que existan módulos, herramientas o protocolos implementados. Consultar ROADMAP.md para el estado vigente. La siguiente fase es la fundamentación del diseño.
