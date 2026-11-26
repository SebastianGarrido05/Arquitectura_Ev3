"""Punto de entrada de la API REST de ShopFast."""

from fastapi import FastAPI

from app.schemas import RecommendationRequest, RecommendationResponse
from app.services.recommendations import get_recommendations

app = FastAPI(
    title="ShopFast EP3 API",
    description=(
        "API inicial para el proyecto ShopFast. La ruta de recomendaciones "
        "usa datos de demostración; todavía no invoca un modelo ML ni AWS."
    ),
    version="0.1.0",
)


@app.get("/", tags=["Inicio"])
def home() -> dict[str, str]:
    """Entrega información básica sobre el servicio."""

    return {
        "project": "ShopFast EP3",
        "message": "API inicial funcionando",
        "docs": "/docs",
    }


@app.get("/health", tags=["Salud"])
def health_check() -> dict[str, str]:
    """Permite comprobar si la API está activa."""

    return {"status": "ok", "service": "shopfast-api", "version": app.version}


@app.post(
    "/api/v1/recommendations",
    response_model=RecommendationResponse,
    tags=["Recomendaciones"],
)
def create_recommendations(
    request: RecommendationRequest,
) -> RecommendationResponse:
    """Recibe candidatos y devuelve un ranking de demostración."""

    return get_recommendations(request)
