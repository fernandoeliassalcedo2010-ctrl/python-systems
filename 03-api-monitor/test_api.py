from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_login_correcto():
    response = client.post(
        "/login",
        data={"username": "Fernando", "password": "12345678"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_incorrecto():
    response = client.post(
        "/login",
        data={"username": "Fernando", "password": "malapassword"}
    )
    assert response.status_code == 401

def test_perfil_sin_token():
    response = client.get("/perfil")
    assert response.status_code == 401

def test_perfil_con_token():
    response_login = client.post(
        "/login",
        data={"username": "Fernando", "password": "12345678"}
    )
    token = response_login.json()["access_token"]
    
    response = client.get(
        "/perfil",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert "Bienvenido, Fernando" in response.json()["mensaje"]