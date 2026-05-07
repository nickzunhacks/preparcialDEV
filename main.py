from fastapi import FastAPI
from models.libro import Libro
from dbOperations.create_all_tables import create_db, Conversacion
from dbOperations.libroOperations import (create_libro,
                                          obtener_todos_libros,
                                          obtener_libro,
                                          actualizar_libro)
app = FastAPI(lifespan=create_db)
@app.get("/")
def saludo():
    return {"Hello":"World"}

@app.get("/libros")
def libros_todos_get(session: Conversacion):
    return obtener_todos_libros(session)

@app.get("/libro")
def libro_get(session: Conversacion, id: int):
    return obtener_libro(session, id)
@app.post("/libro")
def libro_post(libro: Libro, session: Conversacion):
    return create_libro(libro, session)

@app.patch("/libro")
def libro_patch(id:int, descripcion: str, session: Conversacion):
    return actualizar_libro(id, descripcion, session)