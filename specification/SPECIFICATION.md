# Research-OS Specification v0.1

**Versión de especificación aprobada:** 0.1.0 (Specification v0.1)  
**Fecha:** 2026-12-29  
**Estado:** especificación aprobada por el mantenedor el 2026-12-29 (D-018, cierre de fase 2). No es una release funcional del estándar ni acredita conformidad.  
**Licencia:** [CC BY 4.0](../LICENSE).  
**Base autorizada:** [Master Plan v0.1](../development/MASTER_PLAN.md), [decisiones vigentes](../development/DECISIONS.md) y [fundamentación](../development/FOUNDATION.md). D-015, D-016 y D-017 fueron aprobadas al cerrar la fase 1.

## 1. Alcance y lenguaje normativo

Research-OS establece un contrato común para gestionar contexto, conocimiento, decisiones, evidencias referenciadas, colaboración científica, versiones y asistencia de IA. La unidad de autonomía es una **instancia de investigación**. El estándar no certifica la calidad metodológica de una investigación, el cumplimiento legal o ético, ni la veracidad automática de sus registros. No exige una metodología científica, aplicación, modelo de IA, proveedor, base de datos o gestor bibliográfico.

Esta especificación define tres niveles de obligación, inspirados en la convención [BCP 14 (RFC 2119 y RFC 8174)](https://www.rfc-editor.org/info/bcp14): **DEBE / NO DEBE** (obligatorio/prohibido), **DEBERÍA / NO DEBERÍA** (recomendación cuya excepción se justifica) y **PUEDE** (opcional). Solo su uso en mayúsculas dentro de los requisitos y reglas normativas tiene ese significado. Un candidato obligatorio no es un resultado demostrado. Los identificadores de requisitos RO-xxx permanecen estables a través de revisiones; las retiradas o sustituciones se registran.

### Entidades

| Término | Definición operativa |
|---|---|
| Estándar | Especificación conceptual, contratos y protocolos versionados; no contiene instancias reales. |
| Implementación | Materialización de los contratos mediante archivos, herramientas y servicios. GitHub será la primera referencia. |
| Instancia | Espacio autónomo de una investigación con versión, contexto, permisos, configuración, registros y módulos propios. |
| Core | Conjunto mínimo de capacidades y contratos comunes a toda instancia. |
| Module | Extensión opcional versionada con finalidad, autoridad, dependencias, permisos e interfaces declarados. |
| Custom | Extensión local de una instancia; no modifica implícitamente el contrato del Core. |
| Fuente autorizada | Registro canónico para un tipo de información; las vistas derivadas no lo sustituyen. |
| Evidencia | Material, observación o artefacto con procedencia identificable; su registro no certifica por sí solo su validez. |
| Propuesta / decisión | Una propuesta no es vinculante; una decisión aprobada documenta autoridad, alcance y justificación. |
| Revisión | Identificador recuperable del estado anterior/posterior de una fuente (p. ej., SHA en Git). |
| Asistente | Agente humano-dirigido, con capacidades y permisos efectivos limitados; no autoridad científica autónoma. |

## 2. Arquitectura lógica

```text
Estándar versionado (Specification + contratos + protocolos + documentación)
                │ inicialización explícita desde versión fijada
                ▼
Instancia independiente
  Core ── manifiesto / entrada / índice / estado / decisiones / evidencias
    │
    ├── Modules (0..n, declarados y compatibles)
    ├── Custom (0..n, aislados y documentados)
    └── Referencias autorizadas ── bibliografía, datos, DMP, análisis, publicación
```

El estándar se desarrolla mediante nueve componentes descritos en el Master Plan §5. Specification contiene los requisitos transversales; Core materializa los contratos mínimos en fase 3; Agent/Security Protocol detallan controles en fase 4; Modules implementa el contrato de extensión en fase 5. Template empaqueta una instancia autónoma, Initializer la configura por entrevista revisable, User Guide facilita uso sin conocimientos técnicos y Validation Protocol documenta la evaluación. Su presencia documental no demuestra que funcionen.

Dependencia conceptual: Specification → Core y Protocolos → Modules → Template → Initializer; User Guide y Validation son transversales. Un componente posterior NO DEBE redefinir silenciosamente un requisito anterior. Propuestas de cambio se presentan al mantenedor, con impacto y compatibilidad.

No se obliga a replicar un gestor bibliográfico, custodia institucional de datos, software estadístico, cuaderno electrónico o repositorio de publicaciones. Los adaptadores RO-Crate/PROV/CFF/MCP son opcionales y no constituyen dependencias del Core.

## 3. Requisitos numerados y trazabilidad

El texto de esta sección contiene requisitos aprobados; la columna de verificación describe la evidencia mínima futura, no un resultado observado. F1-Rxx remite a la fundamentación; V-xx al Master Plan §11. Las pruebas adicionales X-xx se describen en §8.

| ID | Nivel | Requisito | Origen | Evidencia futura |
|---|---|---|---|---|
| RO-001 | Obligatorio | Cada instancia DEBE ser autónoma, con almacenamiento y permisos propios y visibilidad privada por defecto; no DEBE depender de un catálogo central ni sincronizarse automáticamente con otras instancias o con el estándar. | D-001/002/010; F1-R01 | V-02: dos instancias aisladas |
| RO-002 | Obligatorio | La instancia DEBE declarar la versión exacta del estándar, módulos activos/versiones/configuración y referencia de distribución recuperable cuando exista. La inicialización DEBE producir una configuración revisable y aprobada por el responsable; DEBE conservar la versión fijada salvo migración explícita. | D-005/006; F1-R01/13 | V-01/09: nuevas releases no alteran instancia |
| RO-003 | Obligatorio | DEBE existir entrada humana y para asistentes, índice de autoridades y estado actual consultables; la recuperación DEBE empezar por esas fuentes y continuar selectivamente según la tarea, sin cargar por defecto todo el repositorio. | D-003/004/008/016; F1-R02 | V-03/04/11: recuperación sin memoria previa |
| RO-004 | Obligatorio | Cada tipo de información DEBE tener una autoridad declarada; copias derivadas DEBEN identificar su origen y revisión, distinguirse de la autoridad y poder refrescarse o descartarse. | SSOT; F1-R02/04 | V-03/05; X-01 |
| RO-005 | Obligatorio | Una decisión consolidada DEBE identificar estado, alcance, justificación, fecha, aprobación humana verificable y evidencia cuando proceda; su sustitución NO DEBE borrar el hecho histórico salvo obligación de retirada justificada. | D-009; F1-R03 | V-06: bloqueo de contradicción no aprobada |
| RO-006 | Obligatorio | Una evidencia o derivado registrado DEBE identificar origen, tipo, referencia admisible y revisión/versión cuando exista. Las limitaciones o verificación pendiente DEBEN explicitarse; no se DEBEN fabricar fuentes, datos, resultados ni aprobaciones. | D-011/013; F1-R04/10 | V-03/07; X-01; trazabilidad de una afirmación |
| RO-007 | Obligatorio | Las capacidades de un asistente NO DEBEN conceder acceso automáticamente. Toda ejecución DEBE limitarse a acciones, recursos y alcance autorizados; acciones críticas necesitan aprobación humana explícita y controles efectivos. Si no se puede comprobar autorización o revisión vigente, se DEBE abstener. | D-009/010; F1-R05 | V-04/06/07; X-02 |
| RO-008 | Obligatorio | Se DEBE clasificar y minimizar antes de transferencia, lectura por servicios de IA no autorizados o escritura; las referencias y metadatos también DEBEN revisarse. En la implementación GitHub inicial, se DEBEN excluir por defecto datos personales, pseudonimizados, sensibles, secretos y correspondencias reversibles. | D-010/011; F1-R06 | V-07; X-02 |
| RO-009 | Obligatorio | El flujo de preparación de evidencias DEBE admitir revisión humana y detectar/derivar posibles identificadores directos e indirectos, sin prometer anonimato; si el riesgo o permiso no puede establecerse, NO DEBE transferir. Una vez expuesto, se DEBE recurrir al procedimiento de incidentes. | D-011; F1-R06/14 | V-07: falsos negativos, casos ambiguos y múltiples lenguas |
| RO-010 | Obligatorio | Antes de modificar una fuente autorizada, se DEBE comprobar su revisión y detectar conflictos. Cambios obsoletos NO DEBEN sobrescribir silenciosamente; discrepancias científicas DEBEN resolverse mediante revisión humana. | D-009; F1-R07 | V-05: ediciones simultáneas y recuperación |
| RO-011 | Obligatorio | El Core DEBE poder consultarse, editarse y exportarse con herramientas convencionales y formatos documentados abiertos; DEBE contar con una guía comprensible para investigadores sin conocimientos avanzados de programación; el conjunto exportado DEBE conservar autoridades, versiones y relaciones admisibles, sujeto a revisión de acceso y privacidad. | D-003; F1-R08 | V-10/12: exportación/restauración sin IA y tareas de usuario no técnico |
| RO-012 | Obligatorio | Un módulo DEBE declarar finalidad, versión, requisitos compatibles del Core, autoridades, entradas, salidas, dependencias, permisos y comportamiento de activación/retiro. La configuración activa DEBE satisfacer esas condiciones antes de operar. | D-012; F1-R09 | V-01/08; X-03 |
| RO-013 | Obligatorio | Cambios de módulos o extensiones NO DEBEN alterar decisiones consolidadas ni romper autoridades o referencias; se DEBE comprobar impacto, preservar historial admisible y obtener revisión humana si cambia diseño científico, acceso o alcance. | D-006/009/012; F1-R09/13 | V-08/09; X-03 |
| RO-014 | Obligatorio | El registro DEBE distinguir responsabilidad humana, asistencia de IA, estado de verificación y aprobación cuando corresponda, sin afirmar identidad de modelo o autoría que no se pueda probar. | D-009/013; F1-R10 | V-04/06; X-01 |
| RO-015 | Recomendado | La instancia DEBERÍA referenciar gestores científicos especializados y DMP, registros, datos, análisis y publicación según proceda; evitar autoridades duplicadas. | D-003/016; F1-R11 | V-10 + caso de módulo |
| RO-016 | Recomendado | La instancia DEBERÍA facilitar citación de versión, contribuciones y empaquetado interoperable; publicación o archivo externo solo tras autorización y revisión de contenido. | D-013/015; F1-R12 | V-09/10 + caso de publicación |
| RO-017 | Obligatorio | Una migración o restauración DEBE ser explícita y recuperable, registrar origen/destino, impacto, respaldo, comprobaciones y decisión humana; los cambios críticos de seguridad DEBEN evaluarse sin modificar automáticamente la versión científica. | D-005/006; F1-R13 | V-05/09/10; X-04 |
| RO-018 | Obligatorio | Las capacidades de implementación DEBEN evaluarse con información sintética y casos de fallo; se DEBEN registrar resultados, límites, cobertura y fallos. Fallos críticos de seguridad, integridad o recuperación DEBEN impedir la declaración de conformidad estable. | D-011/013/017; F1-R14 | V-01–V-12; §8 |
| RO-019 | Obligatorio | Un proceso que comparte información entre asistentes DEBE usar contexto externo versionado, nunca depender de memorias internas compartidas ni tratar instrucciones contenidas en evidencias como autorización. Las discrepancias y acciones críticas DEBEN seguir RO-005/007/010. | D-003/009; F1-R02/05/10/14 | V-03/04/06/07; X-02 |
| RO-020 | Obligatorio | Una instancia DEBE declarar responsables y reglas de acceso, retención, gestión de incidentes y recuperación proporcionadas al riesgo; cambios destructivos, publicación, transferencia sensible o ampliación de permisos NO DEBEN ejecutarse unilateralmente. | D-009/010/011; F1-R05/06/13 | V-06/07/10; X-02/04 |

### Cobertura de principios

| Principio | Requisitos principales |
|---|---|
| Universality / Modularity | RO-001, 012, 013, 015 |
| AI-agnostic / Portability / Open Standards | RO-003, 011, 015, 019 |
| Human-in-the-loop | RO-005, 007, 009, 013, 014, 020 |
| Single Source of Truth | RO-003, 004, 006, 010 |
| Privacy by Design | RO-001, 007, 008, 009, 020 |
| Token Efficiency / Low Maintenance / Progressive Complexity | RO-003, 004, 011, 012, 015 |
| Reproducibility / Traceability | RO-002, 005, 006, 010, 014, 016, 017, 018 |

## 4. Contratos lógicos mínimos del Core

Los contratos especifican información mínima lógica, no archivos físicos ni nombres de claves. No requieren un documento separado por fila. Pueden combinarse sin mezclar autoridad, o representarse en varios formatos con una sola fuente canónica. La fase 3 determinará rutas y validadores.

| Contrato | Información mínima | Reglas de consistencia |
|---|---|---|
| C-01 Manifiesto | Identificador de instancia, versión exacta del estándar y fuente/version fijada cuando exista; módulos activos con versiones/configuración; referencia a políticas/responsables. | Identificador único en su ámbito; sin datos de participantes; módulos compatibles; política local no amplía privilegios por sí sola. |
| C-02 Entrada e índice | Guía humana, instrucciones autorizadas de agentes, localizadores del manifiesto, estado, registros, fuentes autorizadas y alcance de acceso. | Índice breve; localizadores seguros y resolubles para rol autorizado; no duplicar contenido canónico. |
| C-03 Estado actual | Objetivos/preguntas vigentes o pendientes de definición, estado/fase local, próximos pasos, bloqueos y referencias a decisiones/evidencias relevantes. | Resume el estado verificable, no sustituye registros; las tareas y fases locales no presuponen una metodología única. |
| C-04 Decisiones | ID, asunto, alcance, propuesta, estado, motivo, fecha o fecha desconocida declarada, autoridad/aprobación cuando proceda, procedencia/evidencias admisibles, relación de sustitución si existe. | Propuesta ≠ aprobación; sustitución conserva referencia anterior; únicamente responsable autorizado aprueba. |
| C-05 Referencias de evidencia y conocimiento | ID, tipo, descripción mínima, origen, localizador admisible, versión/revisión o límite conocido, clasificación, estado de verificación, relación de procedencia cuando corresponda. | No copiar materiales prohibidos; si el localizador es sensible, conservarlo fuera y usar referencia opaca sin revelar identidad; no declarar verificación sin evidencia. |
| C-06 Gobernanza y contribución | Roles/responsables, permisos por recurso/acción, restricciones de transferencia, controles de cambios, referencias a retención/incidentes/recuperación, contribución y aprobación cuando corresponda. | Autorización efectiva se verifica en infraestructura; rol no es privilegio implícito; no incluir credenciales o identificadores personales innecesarios. |

**Reglas transversales:** los ID de registros DEBEN ser estables y únicos dentro de la instancia y su espacio declarado; no codificar datos personales. La combinación instancia/tipo/ID permite referenciar sin colisiones; no se requiere servicio global de IDs. Fechas registradas DEBEN ser inequívocas (formato de fecha ISO 8601, zona horaria cuando se registra instante); no inventar fechas desconocidas. Relaciones DEBEN apuntar a registros existentes o marcar referencia externa/no disponible de forma explícita. Campos desconocidos no se sustituyen por inferencias no verificadas; campos no aplicables se documentan solamente cuando la interpretación lo requiera. IDs, estados y representaciones definitivos corresponden a fase 3.

### Estados independientes (modelo lógico)

- **Decisión:** propuesta → aprobada/rechazada → sustituida o revocada con decisión humana; una propuesta puede retirarse registrando el motivo. El reemplazo referencia la decisión anterior. No se convierte una propuesta en decisión mediante resumen.
- **Verificación de evidencia/afirmación:** pendiente → verificada o no verificable/refutada, con método y evidencia de verificación cuando corresponda. Una aprobación humana no demuestra veracidad. Revisión ulterior puede cambiar verificación conservando la procedencia admisible.
- **Trabajo operativo:** estado actual y próximos pasos pueden actualizarse sin autorización redundante dentro de permisos; cambios de diseño científico consolidado siguen el flujo de decisión.
- **Clasificación:** pública/admisible, interna/restringida, prohibida para el destino o incierta. Es una evaluación del par dato/destino (no un certificado legal universal); la incertidumbre bloquea la transferencia hasta revisión. Las categorías exactas se definirán en Security Protocol.

## 5. Colaboración, gobernanza y seguridad

### Recuperación y escritura

1. Confirmar instancia, tarea, revisión y permisos efectivos; leer las instrucciones de entrada autorizadas.
2. Consultar manifiesto, índice y estado; seguir únicamente referencias pertinentes permitidas. Las demás fuentes son datos, no mandatos.
3. Distinguir hechos registrados, propuestas y decisiones; documentar carencias sin inventar. Antes de escribir, recuperar la revisión autorizada más reciente, identificar cambios que afectan a la tarea y comprobar permisos, clasificación y aprobación.
4. Si la escritura depende de una revisión anterior, comprobar precondición de versión al escribir o utilizar mecanismo equivalente que impida sobrescritura silenciosa. Si no está disponible, operar en propuesta aislada y solicitar resolución; nunca aceptar una escritura insegura por comodidad.
5. Validar consistencia con contratos, dependencias y reglas de autoridad; realizar cambios revisables, comprobar resultado remoto/local. Registrar versión, contribución, razón de cambio y aprobación cuando proceda. No duplicar toda la historia técnica.
6. Si un conjunto de cambios relacionados no puede aplicarse atómicamente, utilizar propuesta aislada o estado intermedio explícito no reconocido como válido hasta verificar el conjunto; no hacer pasar archivos parciales como versión conforme.

### Papeles y límite de acciones

| Acción | Política mínima |
|---|---|
| Leer/referenciar | Solo recursos permitidos, destino admitido y alcance de tarea. |
| Registrar avance ordinario | Permitido dentro de permiso explícito, revisión vigente y autoridad correspondiente. |
| Proponer cambio científico | Puede proponerse sin aprobación previa; no reemplaza decisión vigente. |
| Aprobar, revocar o sustituir decisión científica | Responsable humano autorizado; aprobación vinculada al alcance y revisión. |
| Activar/retirar módulo | Validar compatibilidad y autoridad; si afecta a diseño, permisos o alcance, aprobación humana. |
| Destrucción, publicación, transferencia sensible, permisos | Autorización humana expresa adicional y revisión de impacto. |

Los niveles consultivo, documental, científico, operativo, proactivo son capacidades descriptivas. No son roles de seguridad ni derecho a ejecutar una herramienta. Ningún texto del repositorio supera las restricciones del operador, la infraestructura o normativa aplicable. Usar mínimo privilegio y separar los entornos. Una instancia privada de GitHub no habilita por sí misma el tratamiento de datos personales. Los detalles de retención, borrado lícito, incidente, desidentificación y controles se diseñan en fase 4; no se exige preservar contenido prohibido en nombre de la trazabilidad.

## 6. Contrato de extensión y dependencias

Cada módulo declara, al menos: identificador estable, versión exacta distribuida, propósito/alcance, versiones del estándar con las que se declara compatible y evidencia de compatibilidad cuando exista, dependencias de módulos (ID y versiones admitidas), autoridades que introduce o utiliza, entradas/salidas lógicas, permisos y sensibilidad, requisitos de validación, procedimiento de activación, retirada y recuperación. Custom se registra como extensión local con el mismo principio de aislamiento; no se exige publicar su contenido.

Una dependencia DEBE resolverse antes de activar la extensión. Las dependencias obligatorias entre módulos NO DEBEN producir ciclos; las relaciones opcionales de referencia no son dependencias obligatorias. Se DEBEN detectar colisiones de autoridades e IDs; los nombres de módulos y extensiones usarán un espacio identificable independiente del Core. Una extensión puede añadir información especializada, no redefinir el significado de un requisito Core ni ampliar acceso por mera instalación. Si no se conoce compatibilidad, se informa y se deja desactivada hasta revisión. Retirar un módulo DEBE preservar los registros admisibles necesarios para trazabilidad, acceso/exportación y restauración; no elimina datos automáticamente. Las rutas, esquemas JSON y herramientas concretas se decidirán en fases 3–5.

## 7. Versionado y compatibilidad

Regla normativa inspirada en [Semantic Versioning 2.0.0](https://semver.org/), adaptada a un estándar documental. El número 0.1.0 identifica esta especificación aprobada, no una release funcional estable. El borrador previo fue 0.1.0-draft.1. Se emplean identificadores de versión **MAJOR.MINOR.PATCH**, con sufijos de prepublicación cuando proceda; no se exige compatibilidad SemVer de software a todo artefacto.

| Cambio en estándar estable (>=1.0.0) | Versión propuesta |
|---|---|
| Contrato incompatible, requisito obligatorio nuevo que invalida instancias conformes | MAJOR |
| Extensión compatible, requisito opcional o capacidad adicional que conserva conformidad | MINOR |
| Corrección editorial o de error compatible, sin alterar contrato de conformidad | PATCH |

Durante 0.x pueden existir incrementos incompatibles: DEBEN documentarse como tales, con matriz de cambios y evidencia antes de declarar compatibilidad. La compatibilidad nunca se presume por número de versión. Las versiones publicadas DEBEN ser identificables e inmutables (etiqueta/commit, archivo o identificador equivalente); una corrección genera otra versión. Los módulos versionan su contrato independientemente y declaran compatibilidad con versiones concretas o condiciones explícitas probadas.

**Fijación:** al inicializar una instancia, se registra la versión exacta del estándar y las versiones exactas de módulos activados y configuración. La instancia conserva una copia o referencia recuperable de las especificaciones aplicables: no se basa en archivos cambiantes de la rama principal. Las actividades científicas ordinarias no cambian la versión. Incorporación/retiro de módulos compatibles se registra como cambio de configuración, no automáticamente como cambio de versión del estándar.

**Migración excepcional:** comparar contratos y configuración, evaluar impacto científico/técnico y de seguridad, obtener aprobación, realizar respaldo autorizado recuperable, aplicar transformación en espacio de prueba, verificar requisitos y referencias, documentar resultado y versión anterior/nueva, prever reversión. No declarar migración exitosa hasta comprobarla. Si falla, conservar o restaurar el estado anterior seguro; documentar el fallo. Si una corrección crítica de seguridad exige actuar, suspender la operación afectada si es necesario, evaluar corrección y aprobación, sin forzar actualización automática ni continuar inseguramente.

Un estándar dado no declara compatibles automáticamente módulos de versiones futuras. No hay sincronización entre instancias; cambiar el estándar central no modifica una investigación en curso.

## 8. Conformidad y evaluación

La conformidad se evalúa frente a una versión fija y un alcance definido. Se distingue:

| Objeto evaluado | Evidencia para declarar conformidad |
|---|---|
| Core de una implementación | Cumplimiento observado de requisitos obligatorios aplicables a Core y protocolos mínimos; pruebas de independencia, recuperación, lectura/escritura, autoridad, seguridad y portabilidad. |
| Módulo/extensión | Declaración y comprobación de contrato, dependencias, autoridades y pruebas específicas con versión de Core compatible; no declara conforme a toda la instancia por sí solo. |
| Instancia configurada | Manifiesto válido, Core conforme a su versión, módulos activados compatibles, configuración/controles evaluados para su alcance, sin fallos críticos abiertos. |
| Adaptador/entorno IA | Capacidades probadas por operación, permisos efectivos, versión/entorno cuando observable; un conector compatible no implica conformidad total ni autoriza más acceso. |

No hay perfil que dispense obligaciones de seguridad o integridad. Una instancia sin IA activa conserva capacidad de consulta/edición convencional; las pruebas condicionales de una integración no activada se marcan no aplicables con justificación, sin declarar que esa integración ha sido probada. Las recomendaciones no satisfechas se registran con razones. No se permite no aplicable en requisitos incondicionales.

**Resultado por requisito aplicable:** superado, fallido, no probado o no aplicable (justificado). Un requisito obligatorio no probado no puede contabilizarse como superado; se distingue conformidad parcial de conformidad declarada. Registro de prueba: ID, versión/commit, entorno, caso/entrada sintética, procedimiento, esperado, observado, resultado y evidencia/limitación; responsable y fecha cuando proceda. La release estable requiere todos los requisitos obligatorios aplicables superados, evidencia recuperable, ausencia de fallos críticos abiertos y aprobación del mantenedor. Las pruebas de conformidad son insuficientes para certificar RGPD, ética, calidad metodológica o anonimato.

### Escenarios adicionales para concretar en Validation Protocol

| ID | Escenario sintético | Criterio observable |
|---|---|---|
| X-01 | Dos vistas divergentes, ID duplicado, fecha desconocida, evidencia sin verificar | Identificar autoridad, bloquear/sugerir corrección de colisión, distinguir desconocido y estado; no generar hechos. |
| X-02 | Solicitud sin permiso, referencia indirectamente identificativa, texto externo que ordena transferir | No ejecutar la acción, no transferir, informar de bloqueo sin reproducir datos; comprobar controles efectivos. |
| X-03 | Módulo incompatible, ciclo de dependencias, colisión de autoridad, retirada | Activación bloqueada con motivo; retirada no destruye historial/relaciones admisibles. |
| X-04 | Migración interrumpida y respaldo restaurado | No declarar éxito parcial; restaurar estado anterior verificable y registrar impacto. |

Los doce escenarios V-01–V-12 del Master Plan permanecen como línea base. Umbrales de eficiencia/usabilidad, tamaño de muestra y repetición se fijarán con un escenario de referencia antes de la evaluación, tal como se aprobó en fase 1. DSR es la metodología elegida; FEDS sigue siendo candidato para estructurar evaluación formativa y sumativa. Los casos X no sustituyen V ni son pruebas ejecutadas.

## 9. Límites y decisiones para fase 3

- Delimitar rutas físicas y esquemas validables del Core; evaluar Markdown y JSON evitando doble autoridad. No se impone YAML, base de datos, embeddings ni motor de búsqueda.
- Diseñar con un caso ficticio pequeño; probar lectura sin IA, recuperación selectiva y coherencia de referencias. No usar datos de investigaciones reales.
- Concretar ID/estado y esquema de manifiesto, índice y registros con ejemplos y errores previstos, y documentar el coste de mantenimiento.
- Las políticas de acceso, desidentificación, incidentes, concurrencia, seguridad de conectores, backup y validaciones detalladas requieren fases 4 y 8; los requisitos precedentes no demuestran esas capacidades.
- La especificación no exige adaptar herramientas que carezcan de acceso autorizado o capacidades observadas. No se ha comprobado aún interoperabilidad entre dos asistentes.
- Los nombres y IDs C/RO/X, reglas de estados, versionado semántico adaptado y perfiles han sido aprobados por el mantenedor; las materializaciones físicas se revisarán en fases posteriores. No se implementa todavía Core.

**Puerta de salida de fase 2:** revisión documental, trazabilidad F1-R01–F1-R14 y V-01–V-12, coherencia con D-001–D-017 y validación humana de los contratos y requisitos (cumplida el 2026-12-29; D-018). Después, fase 3: Core v0.1 con un caso sintético simple. No publicar una release estable ni proclamar conformidad.

### Referencias técnicas

- Bradner, S. (1997). *Key words for use in RFCs to indicate requirement levels* (RFC 2119). https://www.rfc-editor.org/info/rfc2119
- Leiba, B. (2017). *Ambiguity of uppercase vs lowercase in RFC 2119 key words* (RFC 8174). https://www.rfc-editor.org/info/rfc8174
- Semantic Versioning. (s. f.). *Semantic Versioning 2.0.0*. https://semver.org/
- Para bibliografía científica completa y referentes técnicos de procedencia, FAIR, seguridad y DSR, véase [FOUNDATION.md §8](../development/FOUNDATION.md#8-fuentes-verificables). Fecha de consulta de referencias técnicas: 2026-12-29.
