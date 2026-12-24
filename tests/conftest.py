import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import pedidos

@pytest.fixture(autouse=True)
def reiniciar():
    pedidos.pedidos.clear()
    pedidos.stock.update({k:v[2] for k,v in pedidos.CATALOGO.items()})
    yield
    pedidos.pedidos.clear()

@pytest.fixture
def cliente():
    return TestClient(app)
