# Laboratorio de módulos: tarjetas geométricas ficticias

Los seis archivos JSON contienen registros inventados, no investigación real. No contienen participantes, citas reales inventadas como tales ni resultados científicos. El generador local copia el Core sintético y congela los contratos seleccionados; crea únicamente destinos nuevos. No es el Initializer ni la Template ni un mecanismo de permisos. Desde la raíz:

```bash
python tools/module_check.py demo /ruta/nueva/demo-todos
python tools/module_check.py validate /ruta/nueva/demo-todos
python tools/module_check.py context /ruta/nueva/demo-todos --module mixed
python tools/module_check.py demo /ruta/nueva/demo-literatura --select literature
python tools/module_check.py demo /ruta/nueva/demo-mixto --select quantitative qualitative mixed
python -m unittest discover -s tests -v
```

En Windows sustituir las rutas por carpetas nuevas propias. Instalar opcionalmente las dependencias de desarrollo de `requirements-dev.txt`. El comando context lee manifiesto, entrada y estado, más contrato y registros del módulo seleccionado, sin abrir otras autoridades ni artefactos. No equivale a validación integral ni a autorización; ejecutar validate sobre la copia candidata completa.

Retirada de prueba: en una **copia** registrar nueva decisión ficticia con alcance `module:publication:retired`, válida según Core; modificar solo estado y decision_ref de la entrada correspondiente. Conservar una copia anterior y ejecutar `python tools/module_check.py transition /ruta/copia-posterior --before /ruta/copia-anterior`. Validar y comprobar que el archivo de registros conserva sus bytes y que no se recupera mediante context. Intentar retirar quantitative mientras mixed sigue activo debe bloquear. Para reactivar, conservar contrato y registros, declarar nueva decisión ficticia con alcance active, ejecutar validate. El ciclo no borra archivos ni cambia el estándar. No automatizar esta transición sobre investigaciones reales.
