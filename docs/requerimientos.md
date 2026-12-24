# Requerimientos — Pedidos de restaurante (PR)

## A. Proyecto
Un restaurante recibe pedidos verbalmente y los registra en papel, lo que ocasiona errores de disponibilidad y cobro. El cliente consulta y solicita platos; el cajero controla pedidos y pagos; el administrador consulta ingresos. Módulos: pedidos y pagos. Datos ficticios. Fuera de alcance: pasarelas reales, aplicación móvil, autenticación y persistencia.

## B. Requerimientos
| ID | Requerimiento | Tipo | Usuario | Módulo | Historia |
|---|---|---|---|---|---|
| RF-01 | Consultar platos con stock | RF | Cliente | Pedidos | PR-4 |
| RF-02 | Registrar pedido y calcular total | RF | Cliente | Pedidos | PR-5 |
| RF-03 | Cancelar pedido pendiente antes de 15 minutos y reponer stock | RF | Cliente | Pedidos | PR-6 |
| RF-04 | Registrar pago exacto, sin duplicados | RF | Cajero | Pagos | PR-7 |
| RF-05 | Consultar pedidos por fecha local | RF | Cajero | Pedidos | PR-8 |
| RF-06 | Consultar pendientes sin pago | RF | Cajero | Pagos | PR-9 |
| RF-07 | Liberar pedido impago con 15 minutos o más | RF | Cajero | Pagos | PR-10 |
| RF-08 | Consultar ingresos por fecha local | RF | Administrador | Pagos | PR-11 |
| RNF-01 | Consulta de menú en menos de 2 segundos con 50 pedidos | RNF | Rendimiento | Pedidos | |
| RNF-02 | No permitir sobreventa ni doble reposición en un proceso | RNF | Integridad | Pedidos | |
| RNF-03 | Rechazos de negocio y validación en español | RNF | Usabilidad | Ambos | |
| RNF-04 | Prueba por criterio de aceptación implementado | RNF | Mantenibilidad | Ambos | |

Primera versión: RF-01 a RF-03. RF-04 a RF-08 pendientes. RNF-01 requiere medición específica. CI remoto pendiente de ejecución.
