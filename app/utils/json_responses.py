from fastapi import status
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from typing import Any, Optional


def build_response(error: bool, message: str, data: Optional[Any] = None, http_status: int = status.HTTP_200_OK) -> JSONResponse:
  payload = {
    "error": error,
    "message": message,
    "data": jsonable_encoder(data) if data is not None else None
  }
  return JSONResponse(content=payload, status_code=http_status)


# ---- [ Response functions ] ----

def success_response(message: str = "Datos obtenidos existosamente", data: Any = []) -> JSONResponse:
  return build_response(False, message, data, status.HTTP_200_OK)

def created_response(message: str = "Recurso creado", data: Any = []) -> JSONResponse:
  return build_response(False, message, data, status.HTTP_201_CREATED)

def some_fields_missing_response(resource_name: str = "Faltan algunos campos") -> JSONResponse:
  return build_response(True, resource_name, None, status.HTTP_400_BAD_REQUEST)

def empty_body_response(resource_name: str = "Cuerpo vacío") -> JSONResponse:
  return build_response(True, resource_name, None, status.HTTP_400_BAD_REQUEST)

def invalid_response(resource_name: str = "Inválido") -> JSONResponse:
  return build_response(True, resource_name, None, status.HTTP_400_BAD_REQUEST)

def not_found_response(resource_name: str = "Recurso") -> JSONResponse:
  return build_response(False, f"{resource_name} no encontrado", None, status.HTTP_200_OK)

def conflict_response(resource_name: str = "Recurso") -> JSONResponse:
  return build_response(True, f"{resource_name} ya existe", None, status.HTTP_409_CONFLICT)

def gone_response(resource_name: str = "Recurso") -> JSONResponse:
  return build_response(True, f"{resource_name} ya no está disponible", None, status.HTTP_410_GONE)

def unauthorized_response(resource_name: str = "Sin autorización") -> JSONResponse:
  return build_response(True, resource_name, None, status.HTTP_401_UNAUTHORIZED)

def internal_server_error_response(resource_name: str = "Recurso") -> JSONResponse:
  return build_response(True, f"Error interno del servidor: {resource_name}", None, status.HTTP_500_INTERNAL_SERVER_ERROR)
