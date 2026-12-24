# Pedidos de restaurante

API de ejemplo para consultar platos, registrar pedidos y cancelar pedidos pendientes. Datos ficticios, en memoria (se pierden al reiniciar); no es un sistema de producción.

Proyecto Jira: [PR](https://morenoramosantoni.atlassian.net/jira/software/projects/PR/boards/5/backlog).
Referencia estructural: https://github.com/wleturia-canchas/canchas-reservas. Implementación nueva para el dominio de restaurante.

## Ejecutar
Python 3.11 o superior.

    python -m venv .venv
    # Windows: .venv\Scripts\activate
    # Linux/macOS: source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m uvicorn app.main:app --reload
    python -m pytest

Swagger: http://127.0.0.1:8000/docs

## Funciones disponibles
- PR-4: GET /menu/disponibles
- PR-5: POST /pedidos, ejemplo: `{"cliente":"Ana","items":[{"plato_id":1,"cantidad":2}]}`
- PR-6: POST /pedidos/1/cancelacion (antes de 15 minutos, sin pago).
- PR-3: GET /health y pipeline CI.

Los pagos, consultas diarias y liberación por vencimiento están pendientes (PR-7 a PR-11). No se integran pagos reales ni autenticación.

## Convenciones
Ramas PR-<n>-descripcion, commits PR-<n> Verbo en presente, títulos de PR con clave Jira. Revisar antes de fusionar a main. No simular commits ni aprobaciones. Ver [acuerdos de trabajo](docs/acuerdos-de-trabajo.md).

Tests: se ejecutan en cada PR hacia main con GitHub Actions (workflow CI, job tests).
