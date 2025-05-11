from app.models.item_model import ItemDetail, ItemCreate, ItemUpdate
from app.controllers.controller import GenericController

items_controller = GenericController(table_name="items", model_class=ItemDetail)

# Personalizar el mapeo si la base de datos devuelve 'id' pero el modelo espera 'item_id'
def custom_map_row(row_dict):
    if 'id' in row_dict and 'item_id' not in row_dict:
        row_dict['item_id'] = row_dict.pop('id')
    return ItemDetail(**row_dict)

# Asignar la función personalizada de mapeo
items_controller._map_row_to_model = custom_map_row

def get_items(skip: int = 0, limit: int = 10):
    return items_controller.get_all(skip=skip, limit=limit)

def get_item_by_id(item_id: int):
    return items_controller.get_by_id(item_id)

def create_item(item: ItemCreate):
    return items_controller.create(item.dict())

def update_item(item_id: int, item: ItemUpdate):
    item_data = item.dict(exclude_unset=True)
    return items_controller.update(item_id, item_data)

def delete_item(item_id: int):
    return items_controller.delete(item_id)
