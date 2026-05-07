from sqlmodel import Session, select
from models.libro import Libro, LibroId

def create_libro(libro: Libro, session: Session):
    new_libro = LibroId.model_validate(libro)
    session.add(new_libro)
    session.commit()
    session.refresh(new_libro)
    return new_libro

def obtener_todos_libros(session: Session):
    return session.exec(select(LibroId)).all()

def obtener_libro(session: Session, id: int):
    try:
        return session.exec(select(LibroId).where(LibroId.id == id)).one()
    except:
        return {"Error":"Libro not found"}

def actualizar_libro(id: int, nuevaDescripcion: str, session: Session):

    libro = obtener_libro(session, id)

    if "Error" in libro:
        return libro

    libro.descripcion = nuevaDescripcion
    session.add(libro)
    session.commit()
    session.refresh(libro)
    return libro

