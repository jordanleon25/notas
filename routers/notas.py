"""
Módulo de rutas para gestionar notas usando FastAPI.

Incluye los siguientes métodos:
- GET para obtener notas.
- POST para crear notas.
- PUT para actualizar notas.
- DELETE para eliminar notas.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/notas",
    tags=["notas"]
)

class Nota(BaseModel):
    """
    Modelo que representa una nota.

    Atributos:
    - nota_id (int): ID único de la nota.
    - nota (str): Contenido de la nota.
    """
    nota_id: int
    nota: str

# Base de datos simulada
notas_db = []


@router.post("/")
def crear_nota(nota: Nota):
    """
    Crea una nueva nota.

    Parámetros:
    - nota (Nota): Objeto con ID y contenido.

    Retorna:
    - dict: Mensaje de confirmación y la nota creada.
    """
    notas_db.append(nota)
    return {"mensaje": "Nota creada", "nota": nota}



@router.get("/")
def obtener_notas():
    """
    Obtiene todas las notas almacenadas.

    Retorna:
    - list: Lista completa de notas.
    """
    return notas_db



@router.get("/{nota_id}")
def obtener_nota_por_id(nota_id: int):
    """
    Obtiene una nota específica por medio de su ID.

    Parámetros:
    - nota_id (int): ID de la nota.

    Retorna:
    - Nota: Nota encontrada, si existe.
    
    Errores:
    - 404: Si no se encuentra la nota.
    """
    for nota in notas_db:
        if nota.nota_id == nota_id:
            return nota

    raise HTTPException(status_code=404, detail="Nota no encontrada")



@router.put("/{nota_id}")
def actualizar_nota(nota_id: int, nota_actualizada: Nota):
    """
    Actualiza el contenido de una nota existente.

    Parámetros:
    - nota_id (int): ID de la nota a actualizar.
    - nota_actualizada (Nota): Datos nuevos de la nota.

    Retorna:
    - dict: Mensaje y nota actualizada.

    Errores:
    - 404: Si la nota no existe.
    """
    for i, nota in enumerate(notas_db):
        if nota.nota_id == nota_id:
            notas_db[i] = nota_actualizada
            return {"mensaje": "Nota actualizada", "nota": nota_actualizada}

    raise HTTPException(status_code=404, detail="Nota no encontrada")



@router.delete("/{nota_id}")
def eliminar_nota(nota_id: int):
    """
    Elimina una nota por su ID.

    Parámetros:
    - nota_id (int): ID de la nota a eliminar.

    Retorna:
    - dict: Mensaje indicando que la nota fue eliminada.

    Errores:
    - 404: Si la nota no existe.
    """
    for nota in notas_db:
        if nota.nota_id == nota_id:
            notas_db.remove(nota)
            return {"mensaje": "Nota eliminada"}

    raise HTTPException(status_code=404, detail="Nota no encontrada")
