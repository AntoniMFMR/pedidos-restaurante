from app import pedidos
from decimal import Decimal

def enviar(cliente, items, nombre='Ana'):
    return cliente.post('/pedidos', json={'cliente':nombre,'items':items})

def test_registrar(cliente):
    r = enviar(cliente,[{'plato_id':1,'cantidad':2},{'plato_id':4,'cantidad':1}])
    assert r.status_code == 201
    assert Decimal(str(r.json()['total'])) == Decimal('56.00')
    assert pedidos.stock[1] == 8 and pedidos.stock[4] == 11

def test_no_existe(cliente):
    assert enviar(cliente,[{'plato_id':99,'cantidad':1}]).status_code == 404

def test_stock_atomico(cliente):
    assert enviar(cliente,[{'plato_id':1,'cantidad':1},{'plato_id':2,'cantidad':99}]).status_code == 409
    assert pedidos.stock[1] == 10 and not pedidos.pedidos

def test_repetidos(cliente):
    assert enviar(cliente,[{'plato_id':1,'cantidad':6},{'plato_id':1,'cantidad':6}]).status_code == 409
    assert pedidos.stock[1] == 10

def test_cantidad(cliente):
    assert enviar(cliente,[{'plato_id':1,'cantidad':0}]).status_code == 422

def test_cliente(cliente):
    assert enviar(cliente,[{'plato_id':1,'cantidad':1}], '  ').status_code == 422

def test_detalle_vacio(cliente):
    assert enviar(cliente,[]).status_code == 422
