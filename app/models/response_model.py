from pydantic import BaseModel
from typing import TypeVar, Generic

T = TypeVar('T')

class ResponseSchema(BaseModel, Generic[T]):
    success: bool
    data: T
    message: str = None
