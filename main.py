"""
Archivo principal de la API.

Este módulo inicializa la aplicación FastAPI, configura la información
general del proyecto y registra los routers disponibles (como el módulo de notas).
"""

from fastapi import FastAPI
from routers import notas

app = FastAPI(
    title="API de Notas",
    description="""
    API para la gestión de notas.  
    Permite crear, leer, actualizar y eliminar notas utilizando FastAPI.
    """,
    version="1.0.0"
)


# Registrar el router de notas
app.include_router(notas.router)


@app.get("/")
def inicio():
    """
    Endpoint raíz de la API.

    ### Descripción:
    Devuelve un mensaje indicando que la API está funcionando correctamente.

    ### Retorna:
    - **dict:** Mensaje de estado de la API.
    """
    return {"mensaje": "API funcionando"}
