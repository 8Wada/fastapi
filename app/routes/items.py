from fastapi import Depends
from typing import List, Union
from fastapi import Query
from app.models.item_model import Item, ItemDetail, ItemCreate, ItemUpdate
from app.services.item_service import (
  get_items,
  get_item_by_id,
  create_item,
  update_item,
  delete_item,
)
from app.config.routes import route, pagination_params, id_param, router

@route("/items", methods=["GET"], response_model=List[Item], tags=["Items"])
def read_items(params: dict = Depends(pagination_params)):
    return get_items(**params)

@route("/items/{id}", methods=["GET"], response_model=Union[ItemDetail, dict], tags=["Items"])
def read_item(id: int = Depends(id_param), q: Union[str, None] = Query(None, description="Parámetro opcional de búsqueda")):
    return get_item_by_id(id)

@route("/items", methods=["POST"], response_model=ItemDetail, tags=["Items"])
def create_item_endpoint(item: ItemCreate):
    return create_item(item)

@route("/items/{id}", methods=["PUT"], response_model=ItemDetail, tags=["Items"])
def update_item_endpoint(id: int = Depends(id_param), item: ItemUpdate = None):
    return update_item(id, item)

@route("/items/{id}", methods=["DELETE"], response_model=dict, tags=["Items"])
def delete_item_endpoint(id: int = Depends(id_param)):
    return delete_item(id)
