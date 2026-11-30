from contextlib import asynccontextmanager
from pathlib import Path
import logging
import re
import json
from collections import Counter
from datetime import datetime, timezone
from threading import Lock
from time import perf_counter
from uuid import uuid4

import joblib
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field, field_validator

MODEL_PATH = Path(__file__).resolve().parent / "resultados_v2" / "modelo_regulatorio_v2.pkl"
LOGGER = logging.getLogger("asistente_regulatorio")


class Proyecto(BaseModel):
    descripcion: str = Field(min_length=1, max_length=5000)

    @field_validator("descripcion")
    @classmethod
    def validar_descripcion(cls, valor: str) -> str:
        texto = " ".join(valor.split())
        if not texto:
            raise ValueError("La descripción no puede estar vacía.")
        return texto


@asynccontextmanager
async def ciclo_vida(app: FastAPI):
    app.state.metricas = {"total": 0, "errores": 0, "latencia_total_ms": 0.0, "estados_http": Counter(), "clasificaciones": Counter()}
    app.state.metricas_lock = Lock()
    try:
        app.state.modelo = joblib.load(MODEL_PATH)
        LOGGER.info("Modelo regulatorio v2 cargado correctamente")
    except (OSError, ValueError, ImportError, AttributeError) as exc:
        LOGGER.exception("No fue posible cargar el modelo regulatorio v2")
        raise RuntimeError("No fue posible inicializar el modelo regulatorio v2") from exc
    yield
    app.state.modelo = None


app = FastAPI(
    title="Asistente de Evaluación Regulatoria",
    description="Clasificación preliminar de complejidad jurídico-regulatoria de proyectos bancarios",
    version="3.0",
    lifespan=ciclo_vida,
)


@app.get("/")
def inicio():
    return {"mensaje": "Asistente de Evaluación Regulatoria activo"}


@app.get("/salud")
def salud(request: Request):
    return {"estado": "disponible" if getattr(request.app.state, "modelo", None) is not None else "no_disponible",
            "modelo": "v2"}


@app.post("/evaluar")
def evaluar_proyecto(proyecto: Proyecto, request: Request):
    texto = proyecto.descripcion
    palabras = re.findall(r"\b\w+\b", texto, flags=re.UNICODE)
    if len(palabras) < 6 or len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", texto)) < 25:
        request.state.categoria = "Información insuficiente"
        return {"proyecto": texto, "riesgo_identificado": "Información insuficiente"}

    modelo = getattr(request.app.state, "modelo", None)
    if modelo is None:
        raise HTTPException(status_code=503, detail="Modelo no disponible")
    try:
        categoria = str(modelo.predict([texto])[0])
    except Exception as exc:
        LOGGER.error("Error al evaluar la descripción")
        raise HTTPException(status_code=500, detail="No fue posible evaluar el proyecto") from exc
    request.state.categoria = categoria
    return {"proyecto": texto, "riesgo_identificado": categoria}


@app.middleware("http")
async def auditoria(request: Request, call_next):
    if request.url.path != "/evaluar" or request.method != "POST":
        return await call_next(request)
    identificador = str(uuid4())
    inicio = perf_counter()
    estado = 500
    try:
        respuesta = await call_next(request)
        estado = respuesta.status_code
        respuesta.headers["X-Request-ID"] = identificador
        return respuesta
    finally:
        latencia = (perf_counter() - inicio) * 1000
        categoria = getattr(request.state, "categoria", None)
        if categoria not in ("Alto", "Medio", "Bajo", "Información insuficiente"):
            categoria = None
        with request.app.state.metricas_lock:
            m = request.app.state.metricas
            m["total"] += 1
            m["errores"] += int(estado >= 400)
            m["latencia_total_ms"] += latencia
            m["estados_http"][str(estado)] += 1
            if categoria is not None:
                m["clasificaciones"][categoria] += 1
        logging.getLogger("uvicorn.error").info(json.dumps({
            "evento": "evaluacion", "id_solicitud": identificador,
            "fecha_utc": datetime.now(timezone.utc).isoformat(),
            "modelo": "v2", "estado_http": estado,
            "latencia_ms": round(latencia, 3), "clasificacion": categoria
        }, ensure_ascii=False))


@app.get("/metricas")
def metricas(request: Request):
    with request.app.state.metricas_lock:
        m = request.app.state.metricas
        return {"modelo": "v2", "solicitudes": m["total"],
                "errores_http": m["errores"],
                "latencia_promedio_ms": round(m["latencia_total_ms"] / m["total"], 3) if m["total"] else 0,
                "estados_http": dict(m["estados_http"]),
                "clasificaciones": dict(m["clasificaciones"])}
