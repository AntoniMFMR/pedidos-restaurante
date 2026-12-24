from fastapi import FastAPI

app = FastAPI(title='Pedidos de Restaurante')

@app.get('/health')
def health():
    return {'estado': 'OK'}
