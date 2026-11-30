# Continuidad

## 2026-09-30 — base del harness

Objetivo: contexto verificable, selección de fuente activa y mantenimiento documental por proyecto/subproyecto.

Hechos: se incorporaron mapas, checker y nueve tests de rechazo; el verificador central completó las seis unidades el 30-09. El checker aprueba contexto, no despliegue ni desempeño de agentes.

Estado funcional previo: Lint y bundle Remotion pasaron el 2026-09-27. La aprobación visual del video no se realizó en esta auditoría. El lockfile y assets tienen trabajo local sin versionar; CI de aplicación requiere reconciliarlo.

Siguiente paso: verificar la configuración resuelta de OpenCode y la presencia de sus instrucciones/comandos; después trabajar sobre el área solicitada con sus gates. Los casos EVALUATIONS.json todavía no tienen resultados de agente medidos.

## 2026-09-30 — OpenCode comprobado en Windows

La configuración resuelta incluye instrucciones OPENCODE.md y los comandos del harness; mantiene synterolink/deepseek-v4-flash. El checker también valida JSON de OpenCode, sus instrucciones locales y los tres comandos. Sus 11 tests pasaron después de demostrar dos fallos antes del ajuste. La detección de skill harness-docs se confirmó en Tegnamax Ops. No se ejecutó una tarea de modelo ni se midió desempeño autónomo.

Siguiente paso: usar /harness-estado al retomar y los gates funcionales del área al cambiar código.
