# Template v0.1 — informe de pruebas locales (fase 6)

Fecha: 2026-12-29. Prototipo 0.1.0-draft.1; aprobado por el mantenedor (D-024/D-025) el 2026-12-29 en el alcance ensayado. Fuente de componentes previamente aprobados: `ae7a6b15a9e6f5981ed7c03afc40cbccb01fe293`. Se cotejaron 22 blobs de entrada del inventario con los SHA de Git de esa revisión, sin diferencias. Las copias incorporan sus huellas SHA-256. Entorno: Python 3.12.16, jsonschema 4.26.0. No se utilizan participantes, credenciales ni documentos externos.

## Ejecución reproducible

```bash
python -m unittest discover -s tests -v
python tools/template_pack.py ../demo-alpha --id SYN-ALPHA
python tools/template_pack.py ../demo-beta --id SYN-BETA --modules quantitative qualitative mixed
```

Resultados: 114/114 pruebas superadas (13 nuevas + 101 de regresión; ejecutar en destino de prueba nuevo). Las dos instancias son generadas por el mismo empaquetador; no son copias de una investigación ni se crean repositorios remotos.

| Prueba | Resultado observado / alcance | Requisito |
|---|---|---|
| Core solo y perfil mixto explícito, seis módulos seleccionables | Manifiestos compatibles, dependencias, registros vacíos, acta ficticia; PASS | RO-001/002/012 |
| Dos carpetas nuevas con IDs distintos | Editar estado de Alpha no altera ningún archivo de Beta; copias locales de ambas verificadas e idénticas en bytes | RO-001, V-02 (parcial), V-10 (parcial) |
| Cambio y desaparición de ruta original | Se crea desde una copia exacta del origen; modificación de Specification impide crear nueva instancia desde ese origen alterado; se mueve el origen y la instancia previa sigue verificando sin cambios | RO-002, V-09 (parcial) |
| Copia trasladada y contexto | Verificador empaquetado y consulta de módulo funcionan desde la copia aislada; no modifican archivos | RO-003/011/019, V-03/V-10/V-11 (parciales) |
| Selección duplicada, desconocida o Mixed sin dependencias; ID no sintético | Bloqueo antes de crear carpeta | RO-012/018 |
| Destino existente | Bloqueo, sin modificación | RO-010/018 |
| Cambio de documento congelado, versión de manifiesto o contrato de módulo; marcador incompleto | Bloqueo | RO-002/012/018 |
| Licencias y formatos | Se distribuyen ambos textos y política de licencias; referencia local editable con herramientas convencionales | RO-011/016 |

### Medición de ejemplo

Tamaño de los archivos generados, incluyendo referencia (bytes UTF-8/archivos binarios como en disco), sin historial Git ni entorno Python:

| Instancia | Archivos / bytes totales | Contexto selectivo (archivos / bytes leídos por Reader) |
|---|---:|---:|
| SYN-ALPHA, Core | 28 / 178929 | 3 / 3720 (entrada) |
| SYN-BETA, perfil mixto | 34 / 187267 | 5 / 6161 (entrada y módulo mixed) |

Las cifras de contexto no miden tokens, coste, latencia ni calidad de recuperación; no incluyen la lectura del esquema, intérprete ni comprobación completa. No se incluyen medidas de usabilidad. La comparación de instantáneas de la prueba no demuestra aislamiento de permisos remotos ni de procesos maliciosos.

## Límites y puerta de salida

Se demuestra localmente que dos instancias sintéticas autónomas pueden construirse, editarse, copiarse y verificarse sin consultar main ni el origen mutable. No se efectuó una desconexión de red forzada ni una prueba de control de acceso de GitHub; los comandos usan archivos locales y la dependencia ya instalada. El inventario no firma ni autentica una distribución alterada; no usar paquetes no confiables. Los permisos del perfil están vacíos y las aprobaciones son simuladas. El paquete no implementa seguridad efectiva, migración, backup del historial Git, retención institucional, RGPD, generalización científica, restauración de permisos, colaboración entre LLM ni interfaz por entrevista. No se han creado repositorios nuevos, publicado releases ni probado usuarios no técnicos. El criterio técnico de salida de fase 6 se cumple en este alcance; el mantenedor aprobó dicho alcance y pidió continuar en una conversación separada bajo nueva indicación.
