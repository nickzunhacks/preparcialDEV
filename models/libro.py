from sqlmodel import SQLModel, Field

class Libro(SQLModel):
    nombre: str = Field(min_length=1, max_length=50)
    autor: str = Field(min_length=1, max_length=50)
    descripcion: str = Field(min_length=1, max_length=256)

class LibroId(Libro, table=True):
    id: int | None = Field(default=None, primary_key=True)