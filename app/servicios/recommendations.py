"""Lógica inicial de recomendaciones basada en popularidad de demostración.

Esta versión NO usa un modelo entrenado ni consulta inventario. La idea es
permitir probar el contrato de la API antes de integrar Machine Learning y AWS.
"""

from app.schemas import (
    RecommendationRequest,
    RecommendationResponse,
    RecommendedProduct,
)

# Catálogo ficticio y pequeño para probar el flujo. No representa el catálogo real.
DEMO_CATALOG = [
    {
        "product_id": "P17",
        "name": "Audífonos inalámbricos",
        "category": "audio",
        "baseline_score": 0.92,
    },
    {
        "product_id": "P28",
        "name": "Parlante Bluetooth",
        "category": "audio",
        "baseline_score": 0.84,
    },
    {
        "product_id": "P35",
        "name": "Teclado mecánico",
        "category": "computacion",
        "baseline_score": 0.79,
    },
    {
        "product_id": "P41",
        "name": "Mouse inalámbrico",
        "category": "computacion",
        "baseline_score": 0.73,
    },
]


def get_recommendations(
    request: RecommendationRequest,
) -> RecommendationResponse:
    """Devuelve candidatos ordenados por un puntaje fijo de demostración."""

    candidate_ids = set(request.candidate_product_ids)
    requested_category = request.category.strip().lower()

    eligible_products = [
        product
        for product in DEMO_CATALOG
        if product["product_id"] in candidate_ids
        and product["category"] == requested_category
    ]

    ranked_products = sorted(
        eligible_products,
        key=lambda product: product["baseline_score"],
        reverse=True,
    )[: request.limit]

    if not ranked_products:
        return RecommendationResponse(
            request_id=request.request_id,
            status="omitted",
            mode="baseline_demo",
            message=(
                "No hay productos de demostración que coincidan con la categoría "
                "y los candidatos recibidos."
            ),
            products=[],
        )

    products = [
        RecommendedProduct(
            product_id=product["product_id"],
            name=product["name"],
            category=product["category"],
            baseline_score=product["baseline_score"],
            reason="Ordenado por puntaje fijo de popularidad de demostración.",
        )
        for product in ranked_products
    ]

    return RecommendationResponse(
        request_id=request.request_id,
        status="ok",
        mode="baseline_demo",
        message=(
            "Respuesta de demostración. Este resultado no proviene de un modelo "
            "de Machine Learning ni valida inventario."
        ),
        products=products,
    )
