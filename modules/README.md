# Research-OS Modules v0.1 — prototipo aprobado

**Perfil de extensión 0.1.0-draft.1;** compatible de manera experimental con Specification 0.1.0 y Core 0.1.0-draft.1. Propuestas P-012/P-013 aprobadas por el mantenedor (D-022/D-023, 2026-12-29) en alcance sintético. No es release, Template ni permiso para datos reales.

## Alternativas

- Carpetas/documentos sin contrato: sencillas, pero no permiten verificar colisiones, dependencias o versiones.
- Motor de plugins ejecutables: potente, pero añade código de terceros, permisos, dependencias y superficie de ataque.
- **Contrato declarativo + registros JSON por módulo** (recomendado): extensiones portables, consultables sin IA, validación local; coste de aprender campos y revisar referencias. No hay ejecución de plugins ni sincronización.

## Contrato físico común

El perfil del Core original conserva su esquema y las instancias sin módulos siguen siendo válidas. Este perfil candidato añade a su manifiesto `module_profile` y entradas en `modules`: ID estable, versión exacta, estado active/retired, resumen de configuración (objeto vacío en este MVP), huella SHA-256 del contrato congelado, referencia a decisión de ciclo de vida aprobada. Las autoridades del Core no se modifican. Cada entrada declara por su contrato una autoridad exclusiva `module.<id>`, rutas fijas `modules/<id>/contract.json` y `records.json`. Cada instancia guarda su copia exacta del contrato, no lee la rama principal mutante. La huella comprueba coherencia, no autenticidad de distribución.

[module.schema.json](module.schema.json) define las formas portables de entrada, contrato y registros; el validador comprueba además coherencia entre archivos. El contrato declara propósito, versiones de Specification/Core admitidas, evidencia prevista, dependencias obligatorias exactas, autoridad, entradas/salida, permisos solicitados, sensibilidad, validación, activación, retirada, recuperación y tipos de registro. Los permisos solicitados **no se conceden** ni amplían la gobernanza: solo se podrá operar cuando el responsable autorice el recurso y el control efectivo lo permita. El validador es de solo lectura y acepta únicamente un laboratorio sintético; no implementa acceso real. Custom queda sin implementar.

Cada tipo de registro tiene campos de texto no vacío definidos por el catálogo; los registros contienen ID `<module>:NNN`, tipo, campos, estado draft/recorded (no verificación), referencias `DEC-...`, `EV-...` y relaciones `<module>:NNN`. No duplicar decisiones consolidadas, evidencias ni bibliografía custodiada: referenciarlas. Los campos de texto representan descripción o propuesta, no aprobación. Las verificaciones y procedencia se consultan en Core; ningún estado del módulo convierte un registro en decisión o resultado verificado. La información desconocida se explicita sin inventar. Las referencias a evidencias no admisibles quedan bloqueadas en el laboratorio; los datos reales requieren protocolos aprobados y controles efectivos.

| Módulo | Autoridad especializada (no sustituye Core) | Dependencia obligatoria |
|---|---|---|
| [Literature](literature/contract.json) | Búsqueda, inventario referenciado, cribado, síntesis | Ninguna |
| [Design](design/contract.json) | Preguntas, diseño/muestreo y estado ético; decisiones en Core | Ninguna |
| [Quantitative](quantitative/contract.json) | Instrumentos, diccionario, análisis, resultados referenciados | Ninguna |
| [Qualitative](qualitative/contract.json) | Recogida, corpus referenciado, códigos, memos, hallazgos | Ninguna |
| [Mixed](mixed/contract.json) | Integración y relaciones entre resultados | Quantitative + Qualitative en esta revisión inicial |
| [Publication](publication/contract.json) | Manuscrito, contribuciones, afirmaciones y revisión | Ninguna |

Mixed exige ambos módulos en este primer perfil para comprobar integración verificable; futuras variantes con análisis externo podrán declararse explícitamente. Los demás son independientes: por ejemplo, publicar sin módulo Literature es posible si existen las fuentes Core pertinentes. Una relación a otro registro no equivale a dependencia obligatoria.

## Ciclo de vida

1. Revisar versión, contrato congelado, dependencias, colisiones y efectos científicos/de acceso. Preparar propuesta aislada y respaldo autorizado; no ampliar permisos.
2. Registrar decisión aprobada en Core con evidencia/rol humano (en el laboratorio, simulada). La referencia de la entrada identifica una decisión aprobada cuyo alcance es `module:<id>:active` o `module:<id>:retired`. El historial de decisiones permanece.
3. Preparar registros y manifiesto en la misma revisión candidata; validar todos los contratos y relaciones, no declarar válido un conjunto parcial. Usar control concurrente del Agent Protocol; no sobrescribir ni instalar automáticamente. La herramienta no ejecuta estas escrituras.
4. Retirar significa cambiar estado a retired, conservar registros, contrato, referencias históricas y decisiones; bloquear si quedan dependientes activos. No abrir registros retirados por defecto. Reactivar la versión conservada con una nueva decisión, verificar dependencias y permisos. Migrar versiones exige protocolo de migración, no es una reactivación.
5. Restaurar desde copia autorizada, revisar clasificación y permisos, comprobar contenido, referencias y huellas. Retención y eliminación legítima siguen Security Protocol; no preservar datos prohibidos en nombre del historial.

La comprobación local `transition <copia-posterior> --before <copia-anterior>` compara dos instantáneas completas y rechaza omisión de módulos, migraciones implícitas y alteración de registros durante cambios de estado; no sustituye CAS ni verifica la identidad de quien aprueba. El perfil mantiene un registro de incorporación/retirada por decisiones y Git; no duplica el historial. No impone estructura fija a investigaciones reales. Consulta [ejemplo](../examples/modules-synthetic/README.md) y [pruebas](../development/MODULE_TEST_REPORT.md). La validación no certifica calidad metodológica, referencias reales, autorización, anonimato ni interoperabilidad.

### Corrección candidata de fase 8 (sin aprobación de integración)

El validador longitudinal de la distribución Template `0.1.0-draft.2` conserva el contrato de módulo `0.1.0-draft.1` y compara también decisiones consolidadas y sus evidencias referenciadas. En una transición de ciclo de vida no se admite alterar su contenido histórico. Una sustitución explícita conserva el predecesor y requiere sucesor aprobado nuevo y referencia de aprobación nueva; el lector comprueba estructura, no identidad ni autorización efectiva. El comparador no implementa por sí solo todos los flujos de revocación, edición científica o migración: se detiene ante cambios fuera del flujo soportado. Requiere una instantánea anterior confiable. La distribución anterior sigue recuperable mediante su commit original, no se actualiza ninguna instancia existente.
