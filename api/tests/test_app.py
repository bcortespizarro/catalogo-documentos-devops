
from src.app import app

# Configurar el cliente de pruebas
cliente = app.test_client()


def test_health():
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200

    datos = respuesta.get_json()

    assert datos["estado"] == "funcionando"


def test_obtener_documentos():
    respuesta = cliente.get("/api/documentos")

    assert respuesta.status_code == 200

    datos = respuesta.get_json()

    assert len(datos) > 0


def test_categorias_documentos():
    respuesta = cliente.get("/api/documentos")

    datos = respuesta.get_json()

    assert all("categoria" in documento for documento in datos)
