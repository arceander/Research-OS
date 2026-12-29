# Research-OS Template v0.1 — prototipo sintético aprobado

**Template 0.1.0-draft.1** · fase 6 · P-014/P-015 aprobadas por el mantenedor (D-024/D-025). Specification 0.1.0, Core y Module Profile 0.1.0-draft.1, protocolos aprobados en fase 4. No es release ni autorización para datos reales.

## Diseño

| Alternativa | Evaluación |
|---|---|
| Fork del estándar o enlace a main | Sencillo inicialmente; arrastra desarrollo e historial o puede cambiar durante el estudio. No satisface autonomía. |
| Carpeta copiable con contratos congelados | Portable, auditable y editable sin IA. Coste pequeño de distribuir documentos y herramientas de referencia. |
| Servicio de inicialización o sincronización | Añade dependencias, permisos, mantenimiento y riesgo. Fuera de fase 6. |

Se aprueba la segunda: un empaquetador local explícito crea una carpeta nueva con Core y solo los módulos elegidos; el catálogo congelado de seis contratos está separado como referencia, no como seis autoridades activas. No instala módulos por inferencia ni crea un proyecto remoto. El perfil sigue siendo sintético, con ID `SYN-...`, permisos declarados vacíos, aprobación ficticia y un acta ficticia de inicialización. No contiene registros científicos de ejemplo ajenos; los registros especializados comienzan vacíos. La versión de Specification y el commit aprobado de fase 5 se fijan en el manifiesto; el inventario de distribución especifica además la revisión de Template, Core, módulos y huellas SHA-256 de los archivos fuente y de empaquetado. Las huellas detectan diferencias respecto a un inventario confiable; no son firma, autenticación ni control de acceso.

## Crear dos instancias locales

Desde una copia confiable del repositorio de esta revisión aprobada, con Python 3.12 y la dependencia indicada en requirements-dev.txt. Si aún no tienes la dependencia, instálala previamente en un entorno autorizado y aislado; ejecuta los comandos a continuación desde la raíz. Los destinos deben ser carpetas **inexistentes** cuyo directorio padre exista.

```bash
python tools/template_pack.py ../demo-alpha --id SYN-ALPHA
python tools/template_pack.py ../demo-beta --id SYN-BETA --modules quantitative qualitative mixed
```

En Windows puedes usar `py -3.12` en lugar de python. Conserva los bytes originales de la revisión: si Git transforma LF en CRLF, las huellas no coincidirán; usa una copia de distribución que no transforme finales de línea. Los dos perfiles son independientes, no comparten autoridades ni se registran en un catálogo. El operador asigna ID diferentes; no hay mecanismo global de unicidad. Mixed no se activa sin ambas dependencias explícitas. Otros módulos se pueden seleccionar por ID (literature, design, quantitative, qualitative, mixed, publication). El empaquetador valida la selección y la revisión congelada antes de escribir, se niega a sobrescribir y marca construcciones incompletas como no utilizables. No reutilices un destino parcial: inspecciónalo y elige una nueva carpeta.

### Anatomía de cada instancia

```text
README.md                 guía humana
AGENTS.md                 entrada del asistente
manifest.json             identidad, versiones, índice, gobernanza
state.json                estado actual
decisions.json            autoridad de decisiones
evidence.json             registro de evidencias
artifacts/initialization.md  acta ficticia
modules/<id>/             contrato y registros (solo módulos elegidos)
_research_os/             referencia congelada: Specification, protocolos,
                          esquemas, catálogo, validadores, licencias,
                          distribution.json y verify.py
```

La copia de contratos activos es una instantánea identificada por su huella; únicamente `modules/<id>/records.json` es autoridad de registros locales. Los documentos normativos congelados conservan sus enlaces originales de desarrollo; no se presupone que todo el historial del repositorio central esté disponible. La documentación local de entrada da los localizadores necesarios.

## Verificar y recuperar contexto

Desde cada carpeta generada:

```bash
python -I -B _research_os/verify.py .
python _research_os/tools/core_check.py context .
```

En el perfil con módulos sustituye el segundo comando por:

```bash
python _research_os/tools/module_check.py context . --module mixed
```

La verificación comprueba las huellas declaradas de la referencia, versión del manifiesto, contratos congelados y consistencia Core/módulos mediante herramientas copiadas. El entorno de Python/dependencias es externo, debe prepararse antes de trabajar sin conexión y no se distribuye. El Core y la guía pueden leerse sin software específico ni IA. La ejecución es para entradas confiables sintéticas; no es una herramienta para inspeccionar paquetes hostiles.

## Exportación y eventual creación remota

1. Cierra las ediciones; comprueba identidad y revisión, autoriza el destino y revisa clasificación. En este laboratorio solo se admiten registros ficticios.
2. Verifica localmente antes de realizar la copia. Copia la carpeta completa a un destino privado nuevo, incluyendo el prefijo `_research_os` y los artefactos referenciados. No omitas los archivos de licencia. Una copia de recuperación mantiene la misma identidad y no equivale a inicializar otra investigación.
3. Verifica la copia en el destino sin usar el repositorio central. Comprueba los contenidos y las huellas. Si buscas conservar historial Git o permisos, usa además un respaldo autorizado de ese historial y configura/valida permisos efectivos por separado; una copia de archivos no lo hace.
4. Si el responsable autoriza una futura prueba remota, crea un repositorio **nuevo y privado** (no fork ni espejo del estándar), verifica su visibilidad y acceso efectivo antes de transferir el material permitido, revisa el contenido que se incorporará y realiza un primer commit. No sincronizar con main, no instalar automatizaciones ni copiar credenciales. Es una instrucción conceptual, no una operación probada en GitHub en esta fase. El prototipo no autoriza crear repositorios para investigaciones reales.

No hay migración automática, entrevista, selección asistida por IA, servicio de distribución, automatización remota ni exportación de datos sensibles. Las condiciones de uso real dependen de la validación posterior. Consulta el [informe de pruebas](../development/TEMPLATE_TEST_REPORT.md).

### Distribución candidata corregida en fase 8

`0.1.0-draft.2` es candidata, no release. Los contratos Specification, Core y Module Profile mantienen su versión, mientras el verificador y las reglas de comparación longitudinal se corrigen. El inventario nuevo fija una revisión fuente diferente; el anterior sigue intacto en el cierre de fase 7. El verificador desde una copia **confiable** contiene una huella independiente del inventario (excepto su propia entrada, que contrasta con sus bytes), rechaza ficheros inesperados de la referencia congelada y ejecuta los validadores en copia temporal comprobada y proceso aislado de Python. El script local no se autentica a sí mismo; ante una copia no confiable usar el verificador de una revisión previamente autenticada, nunca código contenido en esa copia. No garantiza protección frente a intérprete, dependencias instaladas u operador comprometidos, y no reemplaza permisos efectivos. Referencias y documentos históricos permanecen como tales. No migra instancias de `draft.1`.
