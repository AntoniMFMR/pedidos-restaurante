from app import pedidos

def test_menu(cliente):
    r = cliente.get('/menu/disponibles')
    assert r.status_code == 200
    assert len(r.json()['platos']) == 4
    assert {'id','nombre','precio','stock'} <= r.json()['platos'][0].keys()

def test_agotados(cliente):
    pedidos.stock[1] = 0
    assert all(p['id'] != 1 for p in cliente.get('/menu/disponibles').json()['platos'])
