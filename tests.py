from fastapi.testclient import TestClient
from main import app

client = TestClient(app) #le damos la app al cliente

# solo verificamos por estatus_code
def test_libros_todos_get():
    response = client.get("/libros")
    assert response.status_code == 200

def test_libro_id():
    response = client.get("/libro?id=1")
    assert response.status_code == 200


# Se puede testear por lo que debe reponder en el json
def test_libro_id_inexistente():
    response = client.get("/libro?id=100000")
    assert response.json() == {"Error":"Libro not found"}

def test_actualizar_libro_id():
    response = client.patch("/libro?id=1&descripcion=prueba")
    data = response.json()
    assert data['descripcion'] == "prueba"

def test_actualizar_libro_id_inexistente():
    response = client.patch("/libro?id=100000&descripcion=prueba")
    assert response.json() == {"Error":"Libro not found"}

