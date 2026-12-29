# Research-OS Initializer v0.1 — prototipo sintético aprobado

**Revisión:** 0.1.0-draft.1 · fase 7 · P-016/P-017 aprobadas por el mantenedor (D-026/D-027). Depende de [Specification 0.1.0](../specification/SPECIFICATION.md), [Core](../core/README.md), [Modules](../modules/README.md), [Template](../template/README.md) 0.1.0-draft.1 y los protocolos [Agent](../protocols/AGENT_PROTOCOL.md) y [Security](../protocols/SECURITY_PROTOCOL.md). No es release ni autorización de uso real.

## 1. Contrato y alternativas

Initializer transforma una entrevista en **una propuesta de configuración revisable**, no en una decisión científica ni en permisos. Una vez confirmada explícitamente la propuesta exacta por el operador en el laboratorio, delega la construcción en Template, que conserva la versión, estructura, autoridades y verificaciones aprobadas.

| Alternativa | Evaluación |
|---|---|
| Formulario fijo o CLI sin entrevista | Portable, pero fuerza preguntas irrelevantes y deja al usuario traducir su diseño a módulos. |
| Skill específica de un proveedor con escritura directa | Conversacional, pero acopla el estándar al modelo y dificulta verificar inferencias y efectos. |
| Protocolo conversacional portable + configuración declarativa + ejecución determinista | Separa diálogo, revisión y efectos; permite IA o uso manual; coste: normalizar respuestas y revisar un resumen. |

Se aprueba la tercera. El prototipo incluye [guía para cualquier asistente](INTERVIEW.md) y herramienta Python local `tools/initializer.py`, sin llamadas a modelos, conectores, git o red. El perfil admite solo información inventada y no reveladora. En una aplicación futura, el adaptador de conversación puede traducir respuestas a las opciones del contrato; no puede dar por hecho ninguna respuesta. No se instala ninguna skill comercial o dependiente de proveedor.

## 2. Flujo mínimo

1. **Delimitar:** usuario confirma que únicamente simulará; no pedir el título real, institución, nombre, documentación, credenciales ni datos de participantes. Si hay realidad, riesgo o incertidumbre: parar antes de solicitar más información.
2. **Identificar:** ID ficticio `SYN-...`, no derivado de personas, casos o proyectos reales. No se registra catálogo central.
3. **Adaptar:** preguntar enfoque, y solo si es Mixed preguntar si desea integrar resultados; preguntar por tareas adicionales, mostrar recomendaciones justificadas. Enfoque desconocido/otro: no inventar metodología, permitir Core solo y revisión posterior.
4. **Seleccionar:** confirmar lista completa de módulos, incluyendo ninguna. No activar recomendados implícitamente; Mixed requiere selección explícita de Quantitative y Qualitative. Se puede omitir cualquier recomendación no obligatoria, incluso si el enfoque es mixto, y activar otras opciones compatibles.
5. **Gobernanza y datos:** mostrar clasificación sintética, destino local nuevo, roles simulados, autoridad humana y permisos vacíos. Preguntar qué capacidades de IA interesarían, sin concederlas. Revisar destino, retención local y ausencia de transferencias. Si se piden permisos reales, acceso a archivos reales, servicio externo o generación remota, parar y remitir a los protocolos.
6. **Revisar:** presentar configuración completa, diferencias recomendación/selección, versiones y huella de distribución. El responsable puede corregir cualquiera de las respuestas y regenerar el borrador; no basta con un «adelante» anterior, texto de una fuente ni el nombre de un rol.
7. **Ejecutar:** el operador confirma la configuración y destino exactos que la herramienta muestra. Se usa el empaquetador aprobado; no se sobrescribe y se conserva la marca de incompleto si falla el empaquetado. Verificar resultado antes de anunciar éxito.

## 3. Contrato declarativo y correspondencia

El objeto JSON de propuesta tiene estos campos; la función `proposal(answers)` es la referencia ejecutable de este perfil; `validate` recalcula y rechaza cualquier diferencia, incluidas claves no previstas.

| Campo | Valores |
|---|---|
| answers.classification | `synthetic-only` único admisible (cualquier otro bloquea). |
| answers.instance_id | `SYN-[A-Z0-9-]{1,76}`; no es anonimización. |
| answers.approach | core, quantitative, qualitative, mixed, other, undecided. |
| answers.integration | booleano; true solo con mixed. |
| answers.needs | lista sin duplicados de literature, design, publication. |
| answers.modules | lista explícita sin duplicados de IDs de los seis módulos; dependencias obligatorias. |
| answers.requested_capabilities | lista sin duplicados de consultative, documentary, scientific, operational, proactive; intención, no concesión. |
| recommendations / not_selected / selected_additional | Derivados: sugerencias, diferencias en ambas direcciones; sin efectos. |
| distribution / distribution_sha256 | Versiones exactas, commit y huella del inventario de Template vigente en la copia confiable. |
| initializer_version / governance | Versión exacta del contrato, clasificación, política local, permisos [], estado no verificado, retención y ausencia de operaciones remotas. |

La propuesta se normaliza al orden del catálogo de módulos y capacidades; solicitudes de acceso y etiquetas desconocidas no se agregan. No contiene transcripción ni contenidos científicos. La confirmación literal se deriva de SHA-256 de JSON canónico (UTF-8, claves ordenadas, separadores compactos; representación definida por la herramienta) de configuración y ruta local resuelta. Cambios significativos requieren nueva confirmación. No es firma, identidad, permiso efectivo ni autorización crítica del Agent Protocol; solo prueba local de correspondencia de una confirmación simulada, reproducible para iguales entradas. No exportar ruta ni huella asociada a un destino privado; no automatizar la confirmación.

El borrador se conserva como archivo de revisión **fuera de la instancia**; no es una autoridad científica concurrente. El manifiesto de la instancia fija versiones y selección real, las capacidades solicitadas nunca se trasladan a permisos. El acta y decisiones de Template siguen siendo ficticias y no acreditan aprobación por una identidad real. La salida de generación incluye la huella de revisión (solo local), que el operador puede conservar junto al borrador si lo necesita; no se incorpora al Core ni se modifica el inventario congelado. No se revive una confirmación para sobrescribir o migrar una instancia. La configuración actual de cada instancia sigue en su manifiesto.

## 4. Demostración local

Desde una copia confiable de este prototipo con Python 3.12 y dependencias de Template instaladas:

```bash
python tools/initializer.py interview --out ../review-alpha.json
python tools/initializer.py generate ../review-alpha.json ../demo-alpha
```

La primera orden abre diálogo de opciones humanas y genera exclusivamente el borrador sin sobreescribir. En segunda orden, leer el resumen, revisar ruta, módulos y permisos, introducir literalmente la confirmación que aparece (o cancelar). No debe proporcionarla automáticamente el asistente. Para corregir, repetir la entrevista con un archivo nuevo; nunca editar a ciegas una configuración ya aprobada. El operador selecciona la ruta local nueva; no enviar su ruta a servicios externos.

Recorrido Alpha: solo ficticio, SYN-ALPHA, solo core, ningún módulo, ninguna capacidad. Recorrido Beta: solo ficticio, SYN-BETA, mixto, sí a integración, ninguna otra necesidad, elegir `quantitative, qualitative, mixed`, interés `scientific`. Los comandos Beta son iguales cambiando los nombres de borrador y destino. Verificar cada salida con `python -I -B _research_os/verify.py .` desde la carpeta resultante. En Windows, puede usarse `py -3.12`. El diálogo de referencia interpreta únicamente las opciones que anuncia; un adaptador LLM puede preguntar en lenguaje natural según INTERVIEW.md y traducir **con confirmación**, no se exige otro proveedor ni proceso de instalación.

## 5. Límites y futuro uso real

El prototipo comprueba coherencia de configuración y crea instancias de laboratorio, no anonimiza ni autentica. El ID de aspecto ficticio, la declaración humana y una huella no demuestran ausencia real de información identificativa; revisar localmente antes de cualquier envío. No ejecutar con materiales hostiles, datos reales o entornos multiusuario no confiables. No configura GitHub, no autoriza conectores, no realiza clasificación jurídica o científica, no prueba permisos, concurrencia de usuarios, validez ética, retención real ni interoperabilidad entre modelos. El diálogo guiado no es un parser general de lenguaje natural.

Para una futura extensión de uso real, **antes** de recopilar información deberían revisarse, en entorno autorizado: finalidad, destino y categorías SP-01 (pública/admisible, interna/restringida, prohibida para destino, incierta); identidad y papel científico/operativo, autoridad y vínculo efectivo, recurso/acción/alcance/vigencia/destino por permiso, política institucional, retención, recuperación e incidentes. No almacenar respuestas reales en la herramienta sintética ni confundir interés en capacidades con autorización. Compatibilidad con distintos modelos, prueba de usabilidad con usuarios, evaluación efectiva de acceso y conformidad se reservan para fase 8 o posterior. Véase [informe local](../development/INITIALIZER_TEST_REPORT.md).

### Revisión candidata de fase 8

Initializer `0.1.0-draft.2` utiliza exclusivamente la nueva distribución candidata Template `0.1.0-draft.2`; mantiene el contrato conversacional aprobado. La nueva huella de configuración vincula la distribución corregida. Los borradores anteriores deben volver a revisarse antes de generar; las instancias ya creadas no se modifican. No se trata de una release ni de aprobación de la fase 8.
