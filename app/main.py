from fastapi import FastAPI
from app import pedidos

app = FastAPI(title='Pedidos de Restaurante')

@app.get('/health')
def health():
    return {'estado': 'OK'}

@app.get('/menu/disponibles')
def menu():
    return {'platos': pedidos.disponibles()}
