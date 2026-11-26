"""Modelos de entrada y salida de la API."""

from typing import Literal

from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    """Datos mínimos para solicitar recomendaciones de una sesión."""

    request_id: str = Field(min_length=1, max_length=64, examples=["demo-001"])
    session_id: str = Field(min_length=1, max_length=64, examples=["S001"])
    category: str = Field(min_length=1, max_length=40, examples=["audio"])
    candidate_product_ids: list[str] = Field(
        min_length=1,
        max_length=80,
        examples=[["P17", "P28", "P35"]],
    )
    limit: int = Field(default=10, ge=1, le=10)


class RecommendedProduct(BaseModel):
    """Producto incluido en la respuesta de recomendaciones."""

    product_id: str
    name: str
    category: str
    baseline_score: float = Field(ge=0, le=1)
    reason: str


class RecommendationResponse(BaseModel):
    """Respuesta estable que más adelante podrá entregar el modelo ML."""

    request_id: str
    status: Literal["ok", "omitted"]
    mode: Literal["baseline_demo"]
    message: str
    products: list[RecommendedProduct]
