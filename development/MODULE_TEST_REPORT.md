# Fase 5 — informe de pruebas de módulos

**Fecha:** 2026-12-29. **Candidato:** perfil y seis módulos 0.1.0-draft.1; base main c53f84f35d5f4a8d5547703c184050fa67efcc60 (D-018–D-021). Resultados del conjunto de archivos de la propuesta de fase 5; no release ni conformidad. Entorno local Python 3.12.16, jsonschema 4.26.0, Linux; sin acceso a datos o servicios científicos. Ejecución: `python -m unittest discover -s tests -q`: **101/101**, 39 nuevas en [test_modules.py](../tests/test_modules.py) + 62 regresiones de Core y protocolos. La última ejecución tardó 18.576 s (observación, no benchmark).

| Escenario / requisitos | Procedimiento y esperado | Observado |
|---|---|---|
| M-01 (RO-012, V-01) | Construir seis módulos activos, cinco independientes, combinación mixta y perfil vacío; validar estructura y composición. | Superado; seis activos y 20 registros ficticios; independientes y combinación pasan. |
| M-02 (RO-002/012, X-03) | Cambiar huella, versión, compatibilidad o dependencias; crear ciclo y omitir una rama mixta. | Superado; rechazados con motivo. |
| M-03 (RO-004/006/012, X-01/03) | Duplicar módulo/registro, colisionar autoridad, cambiar ruta e ID, alterar tipo/campo, usar referencias inexistentes, evidencia incierta o no registrar evidencia requerida. | Superado; bloqueos observados. |
| M-04 (RO-007/008/020) | Solicitar permiso fuera del perfil; revisar referencias de evidencia. | Superado como validación declarativa sintética, no autorización efectiva. |
| M-05 (RO-013/017, V-08, X-03) | Activar un segundo módulo en instantánea nueva; comparar retirada y reactivación con decisiones simuladas; bloquear retirada con dependiente activo o sin decisión, desaparición de entrada y alteración de registros durante la retirada. | Superado; archivos conservados y referencias históricas resolubles. |
| M-06 (RO-003/011, V-03/10/11) | Leer contexto mínimo, seleccionar un módulo, bloquear selección retirada, copiar a otro directorio y validar. | Superado localmente; sin otros módulos ni artefactos en lectura selectiva; no evalúa calidad de respuesta de IA. |
| M-07 (RO-001/004/018) | Comprobar rechazo del perfil nuevo por validador original, datos Core corruptos y ejecución de 62 regresiones. | Superado; el esquema Core original no cambia; se extrajo helper común de validación. |

### Medidas de recuperación

En el caso `demo` con los seis módulos, `validate` leyó 19 rutas únicas (31 369 bytes); `context` sin módulo, 3 rutas (5 807 bytes); `context --module mixed`, 5 rutas (7 897 bytes). El último devuelve un contexto que lee aproximadamente un 75 % menos bytes que la validación completa. Son tamaños de archivos únicos leídos, no sumas de operaciones de lectura ni tokens; el manifiesto y registros crecen con la complejidad real. No se ha medido calidad de recuperación, latencia representativa o ahorro monetario.

### Límites

- El catálogo contiene contratos declarativos y tipos iniciales de registros, no motores de revisión bibliográfica, análisis estadístico/cualitativo, integración metodológica o publicación; los campos no verifican citas ni resultados.
- Los permisos solicitados, aprobaciones y clasificación son ficticios; los validadores operan sobre entradas locales controladas, no sobre material hostil ni participante real. Validación de forma no garantiza privacidad, autenticidad del contrato, revisión científica, permisos o cumplimiento ético. No utilizar la recuperación selectiva como validación completa; validar la instantánea antes.
- El perfil utiliza contrato congelado y huella local; se necesita distribución confiable, control de revisiones, aprobación y respaldo. La comparación de instantáneas no implementa CAS, no detecta historia ausente anterior a la instantánea inicial, ni acredita autoridad humana. No implementa escrituras automáticas, migración de versiones o Custom; no confundir archivo retirado con eliminación legítima.
- El Core original sigue exigiendo módulos vacíos: se propone un perfil de extensión explícito, no una mutación silenciosa de instancias. Su validación reutiliza el helper del Core sobre la porción base y valida separadamente las nuevas entradas. El empaquetado autónomo de la plantilla se reserva para fase 6.
- Fases 6–10: comprobación de plantilla, inicialización no técnica, traspaso entre asistentes, infraestructura real, permisos, seguridad, exportación, usabilidad y evaluación DSR. Ninguna prueba aquí satisface por sí sola la conformidad global.

**Puerta de salida cumplida en alcance sintético:** módulos activables y combinables en el laboratorio; evidencia reproducible y límites explicitados. P-012/P-013 aprobadas por el mantenedor (D-022/D-023). Fase 6 no iniciada por indicación expresa. La aprobación no modifica el conjunto de pruebas ni acredita uso real.
