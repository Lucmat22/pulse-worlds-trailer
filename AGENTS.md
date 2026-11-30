# Pulse Worlds trailer

## Mapa

- `src/Composition.tsx`: escenas, textos, tiempos y composición `PulseWorldsTrailer` (1920×1080, 30 fps, 360 fotogramas).
- `src/index.css`: estilos globales; `public/`: imágenes y audio usados por `staticFile()`.
- `README.md`: comandos de Remotion. Los videos e imágenes en el proyecto contenedor son referencias y entregables.

## Verificación

- `docs/harness/README.md` documenta gates y recuperación; `docs/harness/EVALUATIONS.json` define tareas de evaluación aún no ejecutadas. Validar el contexto con `python -B scripts/harness_check.py` cuando cambien rutas, scripts o instrucciones.

- Después de cambiar código, ejecutar `npm run lint` y `npm run build` desde esta carpeta.
- Cuando cambien escenas, textos, colores, imágenes, audio o duración, inspeccionar fotogramas del inicio, cada transición y el cierre; escuchar el render final antes de entregarlo.
- Informar qué comandos pasaron, qué fotogramas se revisaron y dónde quedó el render. No afirmar que el video está visualmente aprobado solo porque compila.

## Alcance

- Preservar los cambios locales existentes en `package.json`, `src/`, `public/` y `package-lock.json` hasta conocer su intención.
- No añadir CI basada en `npm ci` hasta que el lockfile esté versionado y el build pase en un checkout limpio.

## OpenCode y continuidad

OpenCode carga docs/harness/OPENCODE.md mediante opencode.json. Leer docs/harness/PROJECT.md para la fuente/subproyectos y WORKLOG.md para el siguiente paso. Actualizar esas referencias y el estado con resultados reales cuando cambien rutas, scripts o decisiones. Comandos disponibles: /harness-estado, /harness-trabajar y /harness-cerrar.
