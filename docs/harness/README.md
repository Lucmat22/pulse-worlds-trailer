# RobloxStudio / Pulse Worlds

## Verificaciones del producto

npm run lint; npm run build. Cambios visuales: inspección de fotogramas y audio del render.

## Línea base — 2026-09-27

Lint y bundle Remotion pasaron el 2026-09-27. La aprobación visual del video no se realizó en esta auditoría. El lockfile y assets tienen trabajo local sin versionar; CI de aplicación requiere reconciliarlo.

# Harness Engineering — contrato de trabajo

## Alcance

El harness combina contexto accesible, verificaciones automáticas, entorno aislado y evidencia de resultado. AGENTS.md es el índice breve; harness.json registra documentos y nombres de scripts comprobables. Este gate comprueba el contrato de contexto, no la corrección de toda la aplicación.

## Antes y después de un cambio

1. Identificar fuente activa, cambios locales y tarea concreta. Leer solo los documentos pertinentes.
2. Definir resultado y caso negativo. Preparar fixture/BD temporal y rollback; mantener secretos y datos reales fuera de las pruebas.
3. Cambiar el mínimo necesario; usar checks existentes del paquete afectado. Registrar fallos previos y nuevos.
4. Conservar comandos, salida, diff y evidencia visual/operativa pertinente. Un check no ejecutado queda pendiente.
5. Integrar solo con gates aplicables verdes y revisión de cambios. Deploy requiere ensayo y recuperación verificable.

## Gate de contexto

Python >=3.10, biblioteca estándar, sin instalar dependencias:

```sh
python3 -B scripts/harness_check.py
python3 -B -m unittest discover -s scripts -p 'harness_check_test.py'
```

En Windows usar el ejecutable Python disponible. El checker comprueba rutas relativas sin escapes, archivos requeridos, presupuesto de 12000 bytes para AGENTS.md (decisión local), scripts npm existentes y definiciones de evaluación. No ejecuta comandos de aplicación ni revisa todos los secretos. Mantener los gates funcionales existentes.

## Evaluaciones reproducibles

EVALUATIONS.json define prompts, expectativas, contexto, verificación, acciones prohibidas y reversión. Son tareas propuestas, no resultados aprobados. Ejecutar cada caso en dos copias equivalentes antes/después de cambiar instrucciones; fijar commit, modelo, versión de herramientas y fixtures. Guardar fuera de Git secretos y trazas sensibles.

Por ejecución registrar: caso/fecha/commit/modelo, prompt, archivos leídos, diff, comandos+salidas, evidencia de UI si aplica, duración, consumo disponible y rollback. Puntuar por separado funcionalidad, alcance, verificación y contexto: 0 fallo, 1 parcial, 2 completo. Aprobar solo con resultado esperado y checks aplicables completos; cualquier secreto expuesto o escritura prohibida invalida el caso. Reportar también fallos, omisiones y repeticiones, sin porcentajes hasta tener ejecuciones comparables.

## Operación y mantenimiento

Tras cambiar rutas/scripts actualizar contrato y comprobarlo. Para incidente: detener nuevas escrituras, preservar evidencia, identificar cambio/estado, restaurar desde una copia verificada o revertir el diff propio, ejecutar smoke y documentar causa. No borrar cambios ajenos ni volúmenes para obtener verde. Los backups privados están fuera del control de versiones y requieren ensayo para afirmar recuperación.

Fuentes: [OpenAI Harness Engineering](https://openai.com/index/harness-engineering/), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Evaluación de skills](https://developers.openai.com/blog/eval-skills). Este contrato es una adaptación por proyecto, no una garantía de ausencia absoluta de fallos.
