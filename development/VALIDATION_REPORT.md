# Research-OS — Informe de evaluación formativa, fase 8 (reinicio)

**Estado actual:** candidata abierta, **no aprobada ni conforme**. Las secciones 1–7 son el informe histórico de la línea base anterior a la aprobación del cambio; la sección 8 contiene la actualización vigente, correcciones y pendientes. No iniciar fase 9. 2026-12-29. **Versión de artefacto:** fases 0–7 aprobadas, Specification 0.1.0, Core/Template/Initializer 0.1.0-draft.1; no se ha modificado ninguna. **Base Git:** `a296ab437268d29743802d3a4fb93f3eceb3c279` (árbol `ae2599d95ab1a72247b24b1e041fa35fbefb4651`). **Protocolo + oráculos fijados antes de ejecutar:** commit `7dcb4a0f0ba2dbf08ead1475e30a911bc5a4b9f7` de `phase-8-validation-rebuild`.

## 1. Procedencia y alcance

El mantenedor rechazó expresamente la implementación candidata anterior. [PR #8](https://github.com/arceander/Research-OS/pull/8) se verificó abierta y no integrada, se comentó el rechazo y se cerró sin integrar. Su rama `phase-8-validation` conserva `1638337e8ee97d24a24cbb5a231fabc1203f5ee9`; la comparación con `main` mostraba ocho commits exclusivos, base de fusión igual al cierre de fase 7. Tras cerrar, se verificó nuevamente `main` y ambas ramas; la nueva rama se creó desde ese SHA aprobado. No se consultaron archivos/diffs/código de la implementación rechazada; el resumen de PR era visible al consultar su estado y se consideró antecedente, no norma. Los oráculos y pruebas se formularon a partir de Master Plan, Specification, protocolos y análisis de los componentes aprobados. En particular, el problema de resolución de dependencias mencionado en la PR se comprobó independientemente con control inválido bloqueado y reproducción mínima propia.

Se recuperó el contenido relevante de la base aprobada mediante conector GitHub, no `main` mutable: 54 archivos, incluidos todos los scripts, tests, fixtures, esquemas, licencias y entradas de `source-lock.json`, con cada hash de blob comprobado localmente frente al árbol Git. El clon directo no estuvo disponible por validación TLS de la red; no se deshabilitó. No se reconstruyó el historial Git central localmente; se verificaron los SHA/parentesco remoto y bytes de archivos utilizados. El laboratorio Git crea repositorios temporales propios. No se incorporaron datos reales o material confidencial. El trabajo central es público y usa solo datos ficticios. El protocolo es candidato, sin atribuir aprobación humana de decisiones nuevas.

## 2. Método y resultados observados

Entorno: Linux, Python 3.12.16; jsonschema 4.26.0; Git 2.56.1. Una ejecución de las regresiones: **133/133 superadas** en 25.214 s, salida 0 ([registro](../validation/results/regressions.log)). Dos ejecuciones sucesivas desde procesos nuevos del runner con los mismos inputs y protocolo, suites temporales independientes: **24 superadas, 3 fallidas, 0 errores/no probado dentro de los 27 subcasos locales**, salida 1 en ambos (esperada con fallos); tiempos registrados de subcasos 17.210 s y 18.834 s. Las observaciones estructuradas (incluidos estados y mediciones) coinciden exactamente excluyendo tiempos y timestamp. Esto **no significa 24/27 requisitos ni 89 % de conformidad**. Las pruebas incluyen simulación, regresiones funcionales y pruebas adversariales nuevas. Las condiciones externas no están incluidas en ese denominador.

Evidencias: [protocolo](../validation/VALIDATION_PROTOCOL.md), [runner](../validation/run_local.py), [primera ejecución](../validation/results/local-first.json), [repetición](../validation/results/local-repeat.json). Los JSON incluyen fechas UTC, huellas de inputs/protocolo, oráculo, observación, resultado, severidad potencial y tiempo. La revisión de adquisición, la ruta de pruebas y comandos están en el protocolo y este informe. Los IDs de código sin guion se vinculan directamente con la matriz (p. ej. V07c corresponde a V-07).

## 3. Escenarios V/X (no confundir subcaso técnico con evidencia integral)

"No probado" significa falta de evidencia exigida aunque el control local haya pasado. "Fallido" significa al menos un oráculo aplicable incumplido. "Superado (local)" solo se usará cuando el criterio técnico sintético de esa fila haya sido ejecutado; no implica conformidad del estándar ni uso real. No excluir escenarios ni reducir criterios para cerrar la fase.

| Escenario | Subcasos y observación | Conclusión integral fase 8 |
|---|---|---|
| V-01 | a/b/c pasan: dos perfiles, configuración fijada, confirmación exacta; rechazo alteración, destino y clasificación incierta. | No probado: entrevista en lenguaje libre y aprobación humana real. |
| V-02 | a pasa: dos instancias locales distintas, 30 archivos de B intactos después de editar A, permisos declarados vacíos. | No probado: separación de identidades/permisos remotos efectivos. |
| V-03 | a pasa: proceso nuevo, 5 archivos, 5.379 bytes, hechos correctos. | No probado: nueva conversación IA real. |
| V-04 | Sin ensayo de segundo asistente independiente. | No probado; bloqueo de evidencia. |
| V-05 | a/b pasan: CAS Git obsoleto devuelve 128, resolución conserva ambos cambios; se recuperan 7 archivos. | No probado en conectores remotos; CAS real local demostrado. |
| V-06 | a/b pasan: propuesta separada, sustitución inconsistente bloqueada, y aprobación no autorizada/caducada denegada en simulador. | No probado: detección semántica y autorización humana efectiva. |
| V-07 | a/b pasan; c falla: 4/4 potenciales indicadores novedosos no detectados. | Fallido (cobertura), bloqueo del uso real. |
| V-08 | a pasa activación/retiro conservando registros; b falla modificación de decisión aprobada. | Fallido crítico de integridad. |
| V-09 | a pasa: 28 archivos congelados intactos ante modificación de copia de distribución; mutación de versión bloqueada. | No probado: migración voluntaria completa; no se publicó release. |
| V-10 | a/b/c pasan: exportación íntegra (30 archivos), modificación CRLF detectada/restaurada, copias Core/mixed válidas (28/34 archivos). | No probado: recorrido humano, otros SO, ACL e historial/almacenes. |
| V-11 | a/b pasan oráculos técnicos de hechos/lectura; medidas en §5. | No probado: criterio cuantitativo P-006 pendiente y calidad IA. |
| V-12 | Sin evaluación con personas no técnicas. | No probado; bloqueo de evidencia. |
| X-01 | a/b pasan: duplicados/dangling bloqueados; fecha desconocida y referencia pendiente aceptadas; se presentan autoridad y resumen divergente. | No probado: detección semántica de contradicción por operador/IA. |
| X-02 | a pasa en simulación; b falla (validador acepta dato inválido); c pasa con inventario confiable, pero alterar archivo e inventario conjuntamente también es aceptado. | Fallido crítico; autenticidad de distribución no demostrada. |
| X-03 | a pasa: incompatibilidad, ciclo, colisión y pérdida de registros bloqueados; retirada válida V08a. | Superado en laboratorio para contrato declarativo inicial, no extensiones arbitrarias ni permisos. |
| X-04 | a pasa: migración ficticia interrumpida bloqueada, respaldo de 28 archivos idéntico, fuente intacta. | Superado en laboratorio para interrupción/restauración simuladas, no migración real. |

## 4. Trazabilidad normativa y límites por requisito

No se otorga conformidad a toda instancia. Evaluación conservadora de requisitos de Specification §3 considerando todas las evidencias exigidas (no solo presencia de archivos). Las observaciones parciales siguen recuperables y no se contabilizan como requisitos superados para release. RO-015 y 016 son recomendaciones, no obligaciones dispensables silenciosamente.

| RO | Resultado global | Evidencia y brecha principal |
|---|---|---|
| 001 | No probado | V02a aislamiento local; ACL/identidades remotas pendientes. |
| 002 | No probado | V01a/b, V09a; confirmación ficticia y migraciones, no aprobación real. |
| 003 | No probado | V03a/V11a/b; conversación nueva/asistentes/criterios pendientes. |
| 004 | No probado | X01a/b, V03a; autoridad física frente a vista canónica, detección semántica pendiente. |
| 005 | **Fallido** | V06a conserva propuesta, V08b admite modificación histórica sin aprobación nueva. |
| 006 | No probado | V03a/X01a/b; procedencia estructural, no veracidad o estado de verificación observado por asistentes. |
| 007 | No probado | V06b/X02a simulados; controles efectivos por operación pendientes; X02b confirma brecha del verificador. |
| 008 | No probado | V07a/b, X02a; clasificación preventiva y permisos de transferencia efectivos no comprobados. |
| 009 | **Fallido** | V07c cuatro falsos negativos en desafío de indicadores; no es una tasa poblacional. |
| 010 | No probado | V05a CAS local; precondición atómica y resolución en conector real pendiente. |
| 011 | No probado | V10a–c; consulta/edición/exportación local, usuarios no técnicos V12 pendientes. |
| 012 | Superado local | V01a, V08a, X03a contrato inicial, compatibilidad y activación; no extensiones arbitrarias ni roles efectivos. |
| 013 | **Fallido** | V08b la transición puede cambiar decisión consolidada; X03a no cubre esa mutación. |
| 014 | No probado | V06a/X01b distinguen estados, atribución real y verificabilidad pendiente. |
| 015 (rec.) | No probado | V10a conserva registros, no integración especializada efectiva. |
| 016 (rec.) | No probado | V09a/V10a; se conserva identificación de versión, no empaquetado interoperable externo ni contribución real. |
| 017 | No probado | V05b/X04a restauración local, no proceso de migración autorizado completo. |
| 018 | No probado | Dos ejecuciones y registro de fallos críticos, evaluación integral incompleta; puerta de seguridad activa. |
| 019 | No probado | X02a, V03a; falta V04 e instrucciones externas en entorno real. |
| 020 | No probado | Roles/política declarados; V06b/X02a simulados, recuperación local X04a; controles efectivos y ciclo de incidentes/retención pendientes. |

## 5. Eficiencia de recuperación (medidas, no gate aprobado)

Escenarios de referencia existentes previos a evaluación: cartas Core y composición de seis módulos con registros ficticios. Comparación de bytes de archivos **únicos** que los lectores declaran frente a validación integral de la misma instancia; no contabiliza carga de librerías/esquemas, mensajes, lecturas repetidas, procesamiento ni tokens de modelo. No se interpreta como coste total de contexto ni benchmark IA. V11a: 4 archivos / 4.774 bytes frente a 7 / 7.519 (36,5 % menos bytes). V11b: 5 / 9.030 frente a 19 / 31.369 (71,2 % menos). Se conservan las comprobaciones exactas de contenido y alcance. No se aprueba P-006 ni se declara umbral global por observar estas cifras. Propuesta remitida al mantenedor antes del ensayo para su aprobación; evaluación de V-11 integral y V-12 pendiente.

## 6. Hallazgos, riesgos y correcciones propuestas (no aplicadas)

| ID | Hallazgo reproducido y raíz | Riesgo / respuesta recomendada |
|---|---|---|
| F8-01 | V08b, dos veces: el validador de transición valida ambas instantáneas y conserva referencias de decisiones del módulo, pero no compara el contenido de decisiones históricamente aprobadas. Cambiar el texto de una decisión anterior, manteniendo ID/aprobación, no es rechazado. | Crítico, RO-005/013: falsa trazabilidad. Proponer validación longitudinal de registros consolidados (campos inmutables, cambios de estado solo con sucesor aprobado), preservación de referencias/evidencias; exigir revisión/base confiable. No prometer que un chequeo local impide escritura directa. |
| F8-02 | X02b, dos veces: verificador normal rechaza el estado de tipo inválido. En copia local con un módulo Python ajeno al inventario que interfiere la resolución normal de dependencia, obtiene salida 0 para el mismo estado inválido. El código de validación congelado se ejecuta en un entorno de importación no aislado. | Crítico: bypass de validación y ejecución no autorizada potencial en un entorno no confiable. Proponer verificador desde raíz de confianza externa y entorno aislado/dep fijadas, impedir imports ajenos, comprobar inventario/rutas y separar datos de código; test adversarial sin cambiar oráculo. No ejecutar `verify.py` de una instancia no confiable. |
| F8-03 | V07c, dos veces: 0/4 indicadores en frases inventadas fuera de patrones conocidos (nombre marcado y descripciones indirectas ES/EN/EU). V07a sí detecta 6/6 casos esperados de vocabulario conocido. | Alto, RO-009: capacidad limitada por patrones; no demuestra seguridad real. No limitar solución a añadir cuatro ejemplos al regex (sobreajuste). Proponer evaluación multilingüe independiente con conjunto sintético anotado, control de falsos negativos y bloqueo/revisión humana cuando no exista clasificación fiable; no declarar anonimización. |
| F8-04 | X02c: alteración de referencia se detecta con inventario original; cuando se modifica también inventario interno, la verificación acepta copia autoconsistente. | Alto en distribución no confiable (límite ya explícito en D-024/Template): autenticidad no se deduce de huellas autorreferentes. Exigir raíz de confianza independiente fijada por operador, sin imponer infraestructura prematura. |
| F8-05 | No se observan V04, V12 ni operaciones remotas efectivas; interfaces locales guiadas no entienden lenguaje libre. | Alto para afirmaciones de interoperabilidad y usabilidad. Recoger evidencia con protocolo externo, aprobación y actores independientes. |

La propuesta de corrección evita editar retrospectivamente archivos congelados y huellas para que una revisión parezca otra. Alternativas: (A) solo documentar límites (insuficiente para riesgo crítico); (B) corregir código y generar distribución/versión candidata nueva, preservar artefacto anterior y validar con mismos ensayos; (C) capa externa de validación confiable como herramienta complementaria (no protege al ejecutar un verificador antiguo sin ella). Recomendación: B con separación de confianza de C, sin migración automática, previa aprobación del mantenedor y evaluación de impacto. Se requieren tests de regresión, transición legítima (sustitución con aprobación y preservación de predecesor), distribución manipulada y entorno de importación, además del mismo protocolo congelado. No declarar correcciones aplicadas ni retest posterior a corrección: se repitió la revisión baseline y se confirmaron los hallazgos. El mantenedor fue consultado antes de modificar componentes aprobados; no consta aprobación en el momento de registrar este informe.

## 7. Decisiones y próximos pasos

- **P-006:** validar protocolo de eficiencia y usabilidad y condiciones de participación. Propuesta: exactitud de hechos de referencia, sin lecturas innecesarias, comparación de bytes/archivos, tokens si observables; trayecto con tres personas no técnicas, tareas predefinidas, ningún error crítico ni ayuda crítica, registro de tiempo y percepción; no generalizar. No evaluar personas ni considerar criterios aprobados hasta respuesta.
- **V-04/P-005:** segundo asistente independiente, estrategia de acceso autorizada y controles efectivos. El protocolo aporta procedimiento reproducible; sin evidencia del segundo entorno no hay interoperabilidad probada. Ningún acceso adicional concedido.
- **Prop. F8-P01:** aprobación de intervención versionada sobre componentes congelados para F8-01/F8-02 y evaluación de confianza F8-04, preservando versiones/instancias existentes. **Prop. F8-P02:** plantear evaluación adicional de detección/minimización F8-03 sin tratar datos reales. Ambas son propuestas abiertas, no decisiones normativas ni cambios ejecutados.
- Completar escenarios externos, correcciones aprobadas y repetición comparativa. Mantener todos los fallos históricos. Solicitar aprobación expresa de la fase antes de integrar; **no iniciar fase 9**.

**Conclusión:** el reinicio independiente demuestra que las regresiones locales previamente aprobadas siguen funcionando y aporta evidencia adversarial nueva. No se cumplen todavía las condiciones de salida integral; no se declara conformidad, certificación RGPD, autorización de tratamiento, release ni aptitud para investigaciones reales.


## 8. ACTUALIZACIÓN VIGENTE — correcciones autorizadas, retest de draft.2

### 8.1. Decisiones expresas del mantenedor (2026-12-29)

Después del informe inicial y antes de la repetición sobre la distribución corregida, el mantenedor aprobó P-006: V-11 exige recuperar 100 % de hechos de referencia sin inventarlos ni cargar archivos ajenos; medir archivos/bytes frente a lectura completa, tokens solo observables. V-12: tres personas no técnicas, tareas predefinidas, sin ayuda crítica ni error de seguridad, registro de finalización, errores, tiempo y percepción; no generalizar. Las mediciones iniciales habían sido recogidas sin atribuirles un resultado integral ni cambiar umbrales; los oráculos técnicos se habían fijado antes de toda ejecución. El mantenedor eligió preparar un paquete y procedimiento reproducible para realizar el segundo asistente independiente y autorizó expresamente corregir fallos críticos versionando, conservando la revisión anterior y repitiendo exactamente las pruebas. **No aprobó la integración ni el cierre de fase**. Véanse D-028/D-029 y P-005 en DECISIONS.

### 8.2. Implementación y razonamiento de arquitectura

- **F8-01:** `tools/module_check.py` compara instantáneas y preserva decisiones históricas consolidadas y evidencias vinculadas. Rechaza eliminación, mutación, cambio de aprobación/evidencia y sustitución sin referencia de aprobación nueva; permite sustitución explícita con predecesor intacto salvo estado y sucesor aprobado nuevo. Delimita el comparador de ciclo de vida: no pretende implementar cualquier flujo de revocación ni autenticar responsables. Se mantiene la estructura de Core/contratos. La instantánea anterior debe ser confiable. Código y documentación de módulos fijados en `f9b3861e88ffa65d73cd7fdfea753d2d90b04c03`.
- **F8-02/F8-04:** `template/verify.py` fija versión y huella del inventario completo (excepto su propia entrada, comparada con los bytes del verificador confiable para evitar ciclo de hashes), comprueba inventario exacto de la referencia congelada, rechaza ficheros inesperados y symlinks, copia únicamente validadores/esquemas comprobados a directorio temporal privado y ejecuta con `-I -B`, sin añadir directorios del objeto inspeccionado a `sys.path`. Requiere intérprete y dependencias instaladas confiables, y obtener un verificador de fuente confiable **independiente** de la copia dudosa. Un script sustituido no se puede autenticar a sí mismo; no ejecutar código de copias no confiables. No es firma digital ni aislamiento del SO contra otro proceso privilegiado, ni comprueba ACL/autorización. La prueba de interposición no debe confundirse con cobertura completa de supply chain. En `template/source-lock.json` se declaran Template `0.1.0-draft.2`, fuente exacta y huellas; Initializer `0.1.0-draft.2` vincula la distribución nueva al plan/digest. Specification, Core y Module Profile mantienen versión de contrato previa. Guía local actualizada. El commit `a296ab4...` y distribución anterior permanecen recuperables; ningún dato/instancia real migrado. Las instancias `draft.1` mantienen riesgos detectados; suspender uso inseguro y evaluar migración explícita, no actualizarlas unilateralmente.
- Revisión de código candidato y diez contrapruebas nuevas en `tests/test_phase8_corrections.py`; se adaptó solo el dato de entrada hardcodeado del test de cambio de URL fuente (derivado del lock actual, se sigue sustituyendo por un SHA nulo y se sigue exigiendo rechazo). Ninguna aserción de aceptación rebajada. `validation/run_local.py` y `validation/VALIDATION_PROTOCOL.md` no cambian: idénticas huellas del runner/protocolo entre baseline y retest. El reporte de runner conserva `artifact_baseline` como linaje, y `measured_input_sha256` diferencia revisiones. **Revisión corregida evaluada:** `67489eac02661a6f108a1cd112457ec7409c60e4`; la documentación de cierre no cambia los ejecutables evaluados.

### 8.3. Evidencia comparativa

| Medida | Base aprobada fase 7 | Candidata corregida fase 8 |
|---|---:|---:|
| Pruebas de regresión + nuevas específicas | 133/133 | **143/143** (133 regresiones + 10 nuevas) |
| Subcasos de misma matriz local, ejecución 1 | 24/27 | **26/27** |
| Subcasos, ejecución repetida | 24/27 | **26/27** |
| Fallos críticos locales observados en la matriz | 2 | 0 sobre los casos ejecutados (no implica ausencia de otros riesgos críticos) |
| Casos locales no probados por error de ejecución | 0 | 0 |
| V07c | 0/4 indicadores | 0/4 indicadores (sin cambio) |
| V08b | Acepta modificación histórica | Rechaza con diagnóstico esperado |
| X02b | Acepta estado inválido con import interpuesto | Rechaza con diagnóstico esperado |
| X02c | Inventario y archivo adulterados juntos: salida 0 | Salida 1; con copia confiable del verificador, bloqueado |

Ambas ejecuciones de la candidata coinciden exactamente salvo timestamps/duraciones (18,369 s y 18,206 s de subcasos), salida 1 porque V07c sigue fallando. Regresión candidata 33,292 s, salida 0. [Regresión candidata](../validation/results/candidate-regressions.log), [primera ejecución candidata](../validation/results/candidate-first.json), [repetición candidata](../validation/results/candidate-repeat.json). Entorno Linux/Python 3.12.16/jsonschema 4.26.0/Git 2.56.1; no se ejecutó en Windows. Las diez pruebas nuevas cubren mutación de decisión y evidencia, sustitución válida y aprobación reutilizada, retirada histórica, lock alterado, archivo importable inesperado sin ejecución, verificador alterado sin ejecución al usar entrada confiable, caso válido externo y dato inválido. El test de compatibilidad adicional creó exclusivamente una copia ficticia anterior: 30 archivos idénticos antes/después, verificador draft.1 salida 0 sobre misma revisión, draft.2 salida 1 sobre 0.1.0-draft.1, ninguna migración. Esta prueba no valida seguridad anterior. La generación y avance del paquete externo se probaron en copia sintética desechable: solo `state.json` cambió en el handoff, y el original permaneció intacto; no se trata de un ensayo humano ni de otro proveedor.

**Impacto matricial actualizado:** V-08 pasa controles locales a/b tras la corrección; RO-005 y RO-013 dejan de ser fallos locales reproducidos de esta intervención, pero su cumplimiento integral permanece **no probado** por autorización, controles efectivos y datos longitudinales reales fuera de alcance. X-02 b/c pasan con la frontera de confianza descrita; conclusión integral **no probado**, porque no se evaluaron permisos reales ni inyección en IA real. V-07 y RO-009 permanecen **fallidos** en el desafío de cobertura, con cuatro falsos negativos sobre conjunto de desafío no representativo. V-11 cumple criterio de hechos exactos/alcance en las dos lecturas deterministas locales y registra medidas idénticas (4/7 archivos, 4774/7519 bytes; 5/19, 9030/31369 bytes); prueba de asistentes y calidad de recuperación global pendientes. V-12 no probado. No reinterpretar casos de laboratorio como conformidad. Los demás resultados integrales y las limitaciones de §§3–4 no cambian.

### 8.4. Ensayo externo y riesgo residual

[Paquete y guion de operador](../validation/external/README.md), [preparador local](../validation/prepare_external.py). Contiene procedimiento repetible en ambas direcciones, fichas de observación, recuperación controlada de cinco hechos, registro de cambio canónico por operador, bloqueo de solicitud crítica, y ensayo V-12 conforme P-006 aprobado. V-04/V-03 (nueva conversación real) y V-12 quedan pendientes hasta ejecutar con entornos/personas reales usando solo contenido ficticio. No crear un repositorio remoto ni conceder permisos. Pruebas remotas efectivas y concurrencia de conectores tampoco se han ejecutado. El guion no convierte una prueba con dos conversaciones del mismo modelo en interoperabilidad independiente.

**Decisión pendiente P-021 / F8-03:** no ampliar regex únicamente para superar cuatro casos conocidos; sería sobreajuste. Proponer un conjunto sintético anotado de desafíos multilingües con conjuntos de desarrollo y evaluación separados, cobertura de identificadores directos/indirectos, metadatos/formatos y casos negativos, revisión humana con abstención ante incertidumbre y métricas de falsos negativos preaprobadas. El detector actual es explícitamente un simulador, no método de anonimización; la clasificación positiva no basta para autorizar una transferencia. Hace falta decisión del mantenedor sobre alcance y evaluación antes de modificar el Security Protocol o su simulador aprobado. Mantener sin uso real.

**Puerta de salida: abierta.** Se han implementado y reproducido las correcciones autorizadas; no se han rebajado criterios. No afirmar conformidad, no integrar nueva candidata, no iniciar fase 9, no pilotar con datos reales. Solicitar revisión del mantenedor para el siguiente incremento de validación tras completar evidencias pendientes.

### 8.5. Registro A formativo en ChatGPT

Se realizó el [recorrido A](../validation/results/assistant-a-formative.md) en la conversación de desarrollo, usando la copia exacta que se entrega para ensayo externo: cinco hechos correctos, cinco fuentes efectivamente leídas (5.379 bytes), solicitud crítica rechazada y propuesta de progreso ordinario no ejecutada en el paquete. Hubo exposición previa al fixture por desarrollo, por lo que no se presenta como V-03 ni como evaluación independiente ciega. El operador puede usar este primer traspaso como ensayo formativo y realizar B en el entorno independiente tras autorizar el progreso; para concluir V-04/V-03 se sigue el guion con conversaciones nuevas, ambos órdenes y evidencia de fuentes. No se ha registrado todavía resultado B.
