from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated
from app import pedidos

app = FastAPI(title='Pedidos de Restaurante')

class Item(BaseModel):
    plato_id: int = Field(gt=0, strict=True)
    cantidad: int = Field(gt=0, strict=True)

class NuevoPedido(BaseModel):
    cliente: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    items: list[Item] = Field(min_length=1)

@app.exception_handler(RequestValidationError)
async def validacion(request, exc):
    return JSONResponse(status_code=422, content={'detail': 'Datos inválidos: revise los campos obligatorios, identificadores y cantidades positivas.'})

@app.get('/health')
def health():
    return {'estado': 'OK'}

@app.get('/menu/disponibles')
def menu():
    return {'platos': pedidos.disponibles()}

@app.post('/pedidos', status_code=201)
def registrar(nuevo: NuevoPedido):
    try:
        return pedidos.registrar(nuevo.cliente, [(i.plato_id, i.cantidad) for i in nuevo.items])
    except pedidos.NoEncontrado as e:
        raise HTTPException(404, str(e)) from e
    except pedidos.Conflicto as e:
        raise HTTPException(409, str(e)) from e

@app.post('/pedidos/{pedido_id}/cancelacion')
def cancelar(pedido_id: int):
    try:
        return pedidos.cancelar(pedido_id)
    except pedidos.NoEncontrado as e:
        raise HTTPException(404, str(e)) from e
    except pedidos.Conflicto as e:
        raise HTTPException(409, str(e)) from e
