from fastapi import APIRouter, Query, Path, Depends
from typing import List, Callable, Type
from app.models.response_model import ResponseSchema
from app.decorators.response_wrapper import wrap_response

router = APIRouter()

# --- Parámetros comunes como dependencias ---
def pagination_params(
  skip: int = Query(0, ge=0, description="Número de registros a omitir"),
  limit: int = Query(10, ge=1, le=100, description="Número máximo de registros (máx 100)")
):
  return {"skip": skip, "limit": limit}

def id_param(
  id: int = Path(..., description="ID")
):
  return id

# --- Decorador genérico para rutas ---
def route(path: str, *, methods: List[str], response_model: Type, tags: List[str] = None) -> Callable:
    """
    Crea un decorador para las rutas con metadata común y respuesta envuelta en ResponseSchema.
    """
    def decorator(func):
        # Aquí envolvemos el response_model en ResponseSchema automáticamente
        return router.api_route(
            path,
            methods=methods,
            response_model=ResponseSchema[response_model],  # El ResponseSchema se genera dinámicamente
            tags=tags or ["General"]
        )(wrap_response()(func))
    return decorator
