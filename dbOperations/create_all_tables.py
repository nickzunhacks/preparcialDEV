from fastapi import FastAPI, Depends
from sqlmodel import Session, SQLModel, create_engine
from typing import Annotated
import os
from dotenv import load_dotenv

load_dotenv()

neon_url = os.getenv("DATABASE_URL_NEON")
engine = create_engine(neon_url, echo=True)

def create_db(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

def create_session():
    with Session(engine) as session:
        yield session

Conversacion = Annotated[Session, Depends(create_session)]
