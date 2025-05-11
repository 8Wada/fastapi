from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    id: int = Field(..., description="ID único del item")
    name: str = Field(..., description="Nombre del item")

    class Config:
        title = "Item básico"

class ItemDetail(BaseModel):
    item_id: int = Field(..., description="ID del item")
    name: str = Field(..., description="Nombre del item")
    description: Optional[str] = Field(None, description="Descripción del item (puede ser nula)")

    class Config:
        title = "Detalle del Item"

class ItemCreate(BaseModel):
    name: str = Field(..., description="Nombre del item")
    description: Optional[str] = Field(None, description="Descripción del item")

    class Config:
        title = "Crear Item"

class ItemUpdate(BaseModel):
    name: str = Field(..., description="Nombre del item")
    description: Optional[str] = Field(None, description="Descripción del item")

    class Config:
        title = "Actualizar Item"