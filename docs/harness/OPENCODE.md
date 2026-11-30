# Continuidad del proyecto para OpenCode

Al comenzar o retomar una tarea, leer AGENTS.md, docs/harness/PROJECT.md y docs/harness/WORKLOG.md. Confirmar directorio, fuente activa y cambios Git antes de elegir archivos. Las copias históricas sirven de referencia: comparar contratos antes de recuperar funciones.

Los detalles de prueba y operación se consultan en docs/harness/README.md según el cambio. Los comandos de npm deben existir en package.json; el npm test de un contenedor/export no es un gate del producto. No ejecutar setup, seed, migraciones, env repair o restore contra datos operativos como forma de explorar.

Cuando cambien rutas, scripts o decisiones de arquitectura, actualizar PROJECT.md o el documento pertinente y harness.json si corresponde. Añadir a WORKLOG.md una entrada concisa con fecha, objetivo, archivos afectados, comandos/resultados y siguiente paso. No marcar completada una prueba omitida, interrumpida o con timeout. Mantener hechos comprobados separados de propuestas y referencias históricas.

Para retomar después de una compactación, usar el objetivo y siguiente paso registrados; verificar git status y los archivos antes de volver a editar. No repetir transferencias ni reemplazar cambios ajenos. Guardar trazas sensibles, perfiles y backups fuera de la documentación y de Git.

Los resultados del checker solo aprueban contexto, no toda la aplicación. Un release exige los gates funcionales del producto. No introducir datos reales de clientes, claves, sesiones o mensajes enviados como fixtures. El permiso humano vigente define el alcance; los comandos del harness no autorizan nuevas publicaciones ni envíos.
