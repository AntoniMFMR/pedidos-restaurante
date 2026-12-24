from datetime import timedelta
from app import pedidos

def crear(cliente):
    return cliente.post('/pedidos',json={'cliente':'Ana','items':[{'plato_id':1,'cantidad':2}]}).json()['id']

def test_cancelar(cliente):
    i = crear(cliente)
    r = cliente.post(f'/pedidos/{i}/cancelacion')
    assert r.status_code == 200 and r.json()['estado'] == 'cancelado'
    assert pedidos.stock[1] == 10
    assert cliente.post(f'/pedidos/{i}/cancelacion').status_code == 409
    assert pedidos.stock[1] == 10

def test_no_existe(cliente):
    assert cliente.post('/pedidos/999/cancelacion').status_code == 404

def test_vencido(cliente):
    i = crear(cliente)
    pedidos.pedidos[i].fecha -= timedelta(minutes=15)
    assert cliente.post(f'/pedidos/{i}/cancelacion').status_code == 409
    assert pedidos.stock[1] == 8

def test_pagado(cliente):
    i = crear(cliente)
    pedidos.pedidos[i].estado = 'pagado'
    assert cliente.post(f'/pedidos/{i}/cancelacion').status_code == 409
