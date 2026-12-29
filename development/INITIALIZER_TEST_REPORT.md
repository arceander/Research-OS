# Initializer v0.1 — informe de pruebas locales (fase 7)

**Fecha:** 2026-12-29. Prototipo 0.1.0-draft.1 aprobado por el mantenedor en alcance sintético (D-026/D-027, 2026-12-29). Base probada: main `867f13c32999b214b52cc8cf5c8d815d8504b18f`, archivos de ejecución, fixtures y tests recuperados por SHA de blob de esa revisión. Python 3.12.16; jsonschema 4.26.0. No se usaron participantes, datos reales, credenciales ni conectores en las pruebas.

## Resultados

```bash
python -m unittest discover -s tests -v
```

**133/133 pruebas locales superadas:** 19 nuevas y 114 regresiones. La línea base de 114 también se ejecutó por separado antes de añadir Initializer. Los diálogos se ensayaron con respuestas guiadas sintéticas; la confirmación de las pruebas la suministra el controlador de tests, no una identidad humana verificada.

| Evidencia / caso | Resultado observado | Trazabilidad |
|---|---|---|
| Entrevista Core y Mixed (6 y 7 preguntas respectivamente); desconocido sin selección | Solo se pregunta por integración en Mixed, permite Core vacío | RO-002/012/015, V-01 parcial |
| Recomendación y selección explícita divergentes; Mixed sin integración | No se activan recomendaciones; diferencia visible | RO-002/012/017 |
| Mixed sin dependencias, módulos duplicados/desconocidos, integración incompatible, campos/ID inválidos | Rechazo | RO-002/012/018 |
| Real, incierto o respuesta desconocida; categorías no admitidas; CLI bloqueada antes de guardar | No se solicita ID/detalles posteriores ni se crea borrador en caso de clasificación inválida | RO-008/009/018 |
| Permisos alterados, huella cambiada, recomendación editada; claves JSON duplicadas | Rechazo del objeto no canónico | RO-002/007/010/018 |
| Sin confirmación o confirmación incorrecta; edición de módulos o cambio de destino | No se crea instancia; revisar de nuevo | RO-002/010/017/018 |
| Destino existente y borrador existente | No sobrescribe ni cambia archivo de control | RO-010/018 |
| Dos instancias, Core y Mixed; interés operativo/proactivo | Manifiestos, versiones, selección y permisos vacíos; verificación de Template superada; intento de repetir sobre mismo destino rechazado | RO-001/002/007/012 |
| CLI: borrador por entrevista, cancelación, revisión exacta y generación | Ejecución mediante subproceso, verificación autónoma del resultado | RO-002/011/015/019; V-01 parcial |

## Observaciones y límites

- Se demuestra el camino local desde un diálogo guiado, configuración JSON revisable y confirmación exacta simulada hasta una instancia funcional según las verificaciones de Template. Los dos recorridos narrativos de INTERVIEW.md son ejemplos escritos, no conversaciones medidas con personas o LLM. No se midió comprensión libre del lenguaje natural, interoperabilidad de IA, carga cognitiva, latencia o tokens.
- No se implementa ni verifica identidad, firma, unicidad global, control efectivo de permisos o aprobación crítica remota. La huella vincula revisión y ruta en un entorno local confiable, no impide que un programa calcule una confirmación o altere archivos; no se probó concurrencia maliciosa ni ejecución con distribución hostil. No tratarlo como barrera de seguridad. Las capacidades solicitadas nunca otorgan acceso.
- El inventario, plantillas, esquemas, contratos, protocolos y versiones aprobados no se modificaron. Se mantiene la aprobación ficticia de Template y el borrador externo como snapshot de revisión, no segunda fuente canónica. La confirmación del operador no autoriza datos reales ni cambios remotos.
- La puerta de salida tiene evidencia técnica inicial de V-01 en laboratorio; aprobación del diseño y revisión humana del incremento registradas por el mantenedor. No se afirma que un usuario no técnico haya completado autónomamente una entrevista libre ni que funcione con diversos modelos. Esa evaluación se reserva para fase 8; no iniciar esa fase sin instrucción expresa.
