from decimal import Decimal
from threading import RLock

CATALOGO = {1: ('Lomo saltado', Decimal('25.00'), 10), 2: ('Arroz con pollo', Decimal('18.00'), 8), 3: ('Ceviche', Decimal('30.00'), 5), 4: ('Chicha morada', Decimal('6.00'), 12)}
stock = {k: v[2] for k, v in CATALOGO.items()}
lock = RLock()

def disponibles():
    with lock:
        return [{'id': k, 'nombre': v[0], 'precio': v[1], 'stock': stock[k]} for k,v in CATALOGO.items() if stock[k] > 0]
