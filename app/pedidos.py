from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from threading import RLock

PERU = timezone(timedelta(hours=-5))
LIMITE = timedelta(minutes=15)
CATALOGO = {1: ('Lomo saltado', Decimal('25.00'), 10), 2: ('Arroz con pollo', Decimal('18.00'), 8), 3: ('Ceviche', Decimal('30.00'), 5), 4: ('Chicha morada', Decimal('6.00'), 12)}
stock = {k: v[2] for k, v in CATALOGO.items()}
lock = RLock()

@dataclass
class Pedido:
    id: int
    cliente: str
    detalle: list[dict]
    total: Decimal
    fecha: datetime
    estado: str = 'pendiente'

pedidos: dict[int, Pedido] = {}

class NoEncontrado(Exception): pass
class Conflicto(Exception): pass

def ahora():
    return datetime.now(PERU)

def disponibles():
    with lock:
        return [{'id': k, 'nombre': v[0], 'precio': v[1], 'stock': stock[k]} for k,v in CATALOGO.items() if stock[k] > 0]

def registrar(cliente, items):
    with lock:
        cantidades = {}
        for plato, cantidad in items:
            if plato not in CATALOGO:
                raise NoEncontrado('El plato no existe')
            if cantidad <= 0:
                raise Conflicto('La cantidad debe ser positiva')
            cantidades[plato] = cantidades.get(plato, 0) + cantidad
        if not cantidades or not cliente.strip():
            raise Conflicto('Cliente y detalle son obligatorios')
        if any(stock[k] < n for k,n in cantidades.items()):
            raise Conflicto('Stock insuficiente')
        detalle = [{'plato_id': k, 'nombre': CATALOGO[k][0], 'cantidad': n, 'precio': CATALOGO[k][1], 'subtotal': CATALOGO[k][1]*n} for k,n in cantidades.items()]
        pedido = Pedido(max(pedidos, default=0)+1, cliente.strip(), detalle, sum((d['subtotal'] for d in detalle), Decimal('0')), ahora())
        for k,n in cantidades.items(): stock[k] -= n
        pedidos[pedido.id] = pedido
        return pedido

def cancelar(pedido_id):
    with lock:
        pedido = pedidos.get(pedido_id)
        if pedido is None: raise NoEncontrado('El pedido no existe')
        if pedido.estado != 'pendiente': raise Conflicto('El pedido no está pendiente')
        if ahora() - pedido.fecha >= LIMITE: raise Conflicto('El plazo de cancelación ha vencido')
        for item in pedido.detalle: stock[item['plato_id']] += item['cantidad']
        pedido.estado = 'cancelado'
        return pedido
