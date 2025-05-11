import inspect
from functools import wraps
from fastapi import status
from fastapi.responses import JSONResponse
import json

def wrap_response(default_message: str = "OK"):
  """
  Decorador para envolver la salida de un endpoint en {
    code: <status_code>,
    message: "<default_message>",
    data: <resultado>
  }.
  Captura también excepciones y devuelve 500 en caso de error.
  """
  def decorator(func):
    is_async = inspect.iscoroutinefunction(func)

    @wraps(func)
    async def async_wrapper(*args, **kwargs):
      try:
        result = await func(*args, **kwargs)
        # Si ya es JSONResponse o Response, no lo reenvasamos
        if isinstance(result, JSONResponse):
          return result
        payload = json.dumps({"code": status.HTTP_200_OK,
                    "message": default_message,
                    "data": result})
        return JSONResponse(content=json.loads(payload), status_code=status.HTTP_200_OK)
      except Exception as exc:
        payload = json.dumps({"code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                    "message": str(exc),
                    "data": None})
        return JSONResponse(content=json.loads(payload), status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @wraps(func)
    def sync_wrapper(*args, **kwargs):
      try:
        result = func(*args, **kwargs)
        if isinstance(result, JSONResponse):
          return result
        payload = json.dumps({"code": status.HTTP_200_OK,
                    "message": default_message,
                    "data": result})
        return JSONResponse(content=json.loads(payload), status_code=status.HTTP_200_OK)
      except Exception as exc:
        payload = json.dumps({"code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                    "message": str(exc),
                    "data": None})
        return JSONResponse(content=json.loads(payload), status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return async_wrapper if is_async else sync_wrapper

  return decorator
