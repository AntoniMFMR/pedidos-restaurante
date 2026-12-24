import pytest
from app import pedidos

@pytest.mark.parametrize("item", [
    {"plato_id": 1, "cantidad": True},
    {"plato_id": True, "cantidad": 1},
])
def test_rechaza_booleanos(cliente, item):
    stock_anterior = pedidos.stock.copy()
    r = cliente.post("/pedidos", json={"cliente": "Ana", "items": [item]})
    assert r.status_code == 422
    assert pedidos.stock == stock_anterior
    assert not pedidos.pedidos
