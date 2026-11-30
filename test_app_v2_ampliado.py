from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from app_v2 import app


TEXTO_VALIDO = (
    "Una institución bancaria implementará contratación digital de créditos "
    "mediante biometría y firma electrónica para sus clientes."
)


class ModeloSimulado:
    def __init__(self, categoria="Alto", error=False):
        self.categoria = categoria
        self.error = error
        self.llamadas = 0

    def predict(self, textos):
        self.llamadas += 1
        if self.error:
            raise RuntimeError("Fallo simulado del modelo")
        return [self.categoria]


@pytest.fixture
def cliente_modelo():
    modelo = ModeloSimulado()
    with patch("app_v2.joblib.load", return_value=modelo) as cargar:
        with TestClient(app) as cliente:
            yield cliente, modelo, cargar


def test_inicio(cliente_modelo):
    cliente, _, _ = cliente_modelo
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert respuesta.json()["mensaje"] == "Asistente de Evaluación Regulatoria activo"


def test_salud(cliente_modelo):
    cliente, _, _ = cliente_modelo
    respuesta = cliente.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "disponible", "modelo": "v2"}


def test_carga_unica_modelo(cliente_modelo):
    cliente, modelo, cargar = cliente_modelo
    for _ in range(3):
        assert cliente.post("/evaluar", json={"descripcion": TEXTO_VALIDO}).status_code == 200
    cargar.assert_called_once()
    assert modelo.llamadas == 3


def test_clasificacion_valida(cliente_modelo):
    cliente, _, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json={"descripcion": TEXTO_VALIDO})
    assert respuesta.status_code == 200
    assert respuesta.json() == {"proyecto": TEXTO_VALIDO, "riesgo_identificado": "Alto"}


@pytest.mark.parametrize("descripcion", ["", "   ", "\n\t "])
def test_descripcion_vacia_o_espacios(cliente_modelo, descripcion):
    cliente, modelo, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json={"descripcion": descripcion})
    assert respuesta.status_code == 422
    assert modelo.llamadas == 0


@pytest.mark.parametrize("cuerpo", [{}, {"descripcion": None}, {"descripcion": 123}])
def test_entrada_invalida(cliente_modelo, cuerpo):
    cliente, modelo, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json=cuerpo)
    assert respuesta.status_code == 422
    assert modelo.llamadas == 0


def test_texto_demasiado_largo(cliente_modelo):
    cliente, modelo, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json={"descripcion": "a" * 5001})
    assert respuesta.status_code == 422
    assert modelo.llamadas == 0


def test_informacion_insuficiente(cliente_modelo):
    cliente, modelo, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json={"descripcion": "asdf qwer zxcv asdf qwer zxcv"})
    assert respuesta.status_code == 200
    assert respuesta.json()["riesgo_identificado"] == "Información insuficiente"
    assert modelo.llamadas == 0


def test_normalizacion_espacios(cliente_modelo):
    cliente, _, _ = cliente_modelo
    respuesta = cliente.post("/evaluar", json={"descripcion": "Una  institución bancaria\nimplementará  contratación digital de créditos mediante biometría y firma electrónica para sus clientes."})
    assert respuesta.status_code == 200
    assert "  " not in respuesta.json()["proyecto"]
    assert "\n" not in respuesta.json()["proyecto"]


def test_modelo_no_disponible(cliente_modelo):
    cliente, _, _ = cliente_modelo
    original = app.state.modelo
    try:
        app.state.modelo = None
        respuesta = cliente.post("/evaluar", json={"descripcion": TEXTO_VALIDO})
        assert respuesta.status_code == 503
        assert cliente.get("/salud").json()["estado"] == "no_disponible"
    finally:
        app.state.modelo = original


def test_error_prediccion():
    with patch("app_v2.joblib.load", return_value=ModeloSimulado(error=True)):
        with TestClient(app) as cliente:
            respuesta = cliente.post("/evaluar", json={"descripcion": TEXTO_VALIDO})
            assert respuesta.status_code == 500
            assert respuesta.json()["detail"] == "No fue posible evaluar el proyecto"
