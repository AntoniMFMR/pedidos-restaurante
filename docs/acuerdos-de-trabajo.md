# Acuerdos de trabajo — Pedidos de restaurante (PR)

## 1. Workflow del tablero

| Estado | Significado | Responsable y momento |
|---|---|---|
| Por hacer (To Do) | Historia priorizada, lista para tomar | Product Owner: registra y prioriza |
| En curso (In Progress) | Implementación, pruebas o revisión en marcha | Desarrollador: toma la historia y crea rama con su clave |
| Listo (Done) | Cambio integrado y CI en verde; para la DoD académica también aprobación independiente | Responsable verifica la DoD; objetivo: transición automática al fusionar el último PR |

Flujos requeridos (configuración pendiente de verificar/activar en la interfaz de Jira):
- PR – Bug entra priorizado: al crear un bug, asigna prioridad High y etiqueta reportado-cliente.
- PR – Tomar historia: al pasar una historia a En curso, asigna al responsable y comenta la rama sugerida.
- PR – PR fusionado → Done: trigger Pull request merged; estado distinto de Listo; JQL `development[pullrequests].open = 0`; transición a Listo; log `Fusionado: {{issue.key}}`.

No se atribuyen a estas reglas las transiciones manuales ya realizadas.

## 2. Definition of Done

- [ ] Criterios de aceptación verificables y cubiertos por pruebas.
- [ ] Pruebas locales y job tests de GitHub Actions en verde.
- [ ] Rama, commits y PR identificados con la clave de Jira.
- [ ] Revisión y aprobación por colaborador independiente.
- [ ] PR fusionado a main; documentación y README actualizados.
- [ ] Evidencia de trazabilidad en Development de Jira.

GitHub ejecuta CI; protección obligatoria de main y automatización de cierre aún pendientes de configuración/verificación. Si no se satisface la DoD, no se considera terminada académicamente y el trabajo pendiente vuelve al backlog. Excepción operativa autorizada: PR-3 a PR-6 se integraron sin aprobación formal; se marcaron Listo manualmente tras validar CI. Esto no acredita la aprobación ni el cierre automático exigidos por la práctica.

## 3. Convenciones de nombres

- Rama: PR-<n>-descripcion-corta.
- Commit: PR-<n> Verbo en presente y cambio concreto.
- Título del PR: PR-<n> título de la historia o tarea.
- Smart commits: omitidos; no se verificó coincidencia de correo y se preserva privacidad.

## 4. Backlog

El propietario del proyecto individual mantiene y prioriza el backlog por valor de negocio. Historias: Como rol, quiero acción, para beneficio; escenarios Dado/Cuando/Entonces. Estimar con 1, 2, 3, 5 u 8 puntos; dividir las de 8. Primero el flujo de pedido, luego cobro y control. Historias PR-4 a PR-11: 19 puntos totales.

## 5. Lectura de métricas del Sprint 1

Sprint PR Sprint 1 (ID 3): inició el 24/12/2026 a las 00:12:59 y cerró a las 00:14:02, hora de Perú. Se planificaron PR-4 (2), PR-5 (3) y PR-6 (2). Las tres quedaron en Listo. Compromiso y completado calculados desde la asignación y estados: 7/7 puntos. No hubo historias pendientes en ese sprint. PR-7 a PR-11 permanecen fuera del sprint.

Burndown reconstruido de transiciones: 7 → 5 → 2 → 0 puntos durante el cierre. No es una captura del gráfico nativo.

| Historia | Lead time (min) | Cycle time (min) |
|---|---:|---:|
| PR-4 | 32.91 | 18.33 |
| PR-5 | 32.92 | 18.32 |
| PR-6 | 32.94 | 18.31 |

Los tiempos se calcularon con fechas reales de creación, En curso y Listo del historial Jira. El código ya estaba integrado antes de iniciar el sprint: fue un cierre operativo tardío, no una medición representativa del esfuerzo de desarrollo. No usar 7 puntos como tendencia ni comparar con otros equipos. Sprint 2: planificar antes de empezar el trabajo, tomar una historia a la vez, asegurar revisión independiente y verificar la protección y automatización antes del primer merge. Proponer PR-7, PR-8 y PR-9 (7 puntos) solo como hipótesis inicial a revisar.
