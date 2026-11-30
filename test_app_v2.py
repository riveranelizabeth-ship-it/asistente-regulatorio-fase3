from unittest.mock import patch
from fastapi.testclient import TestClient
from app_v2 import app


class ModeloSimulado:
    def predict(self, textos):
        return ["Alto"]


def test_salud_y_evaluacion():
    with patch("app_v2.joblib.load", return_value=ModeloSimulado()) as cargar:
        with TestClient(app) as cliente:
            assert cliente.get("/salud").json() == {"estado": "disponible", "modelo": "v2"}
            respuesta = cliente.post("/evaluar", json={"descripcion": "Implementación de contratación digital de crédito con firma electrónica y biometría para clientes bancarios"})
            assert respuesta.status_code == 200
            assert respuesta.json()["riesgo_identificado"] == "Alto"
        cargar.assert_called_once()


def test_descripcion_vacia():
    with patch("app_v2.joblib.load", return_value=ModeloSimulado()):
        with TestClient(app) as cliente:
            assert cliente.post("/evaluar", json={"descripcion": "   "}).status_code == 422


def test_descripcion_insuficiente():
    with patch("app_v2.joblib.load", return_value=ModeloSimulado()):
        with TestClient(app) as cliente:
            respuesta = cliente.post("/evaluar", json={"descripcion": "asdf qwer"})
            assert respuesta.status_code == 200
            assert respuesta.json()["riesgo_identificado"] == "Información insuficiente"
