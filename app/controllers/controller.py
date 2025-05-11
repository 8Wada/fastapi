import pyodbc
from fastapi import status
from fastapi.responses import JSONResponse
from typing import List, Dict, Any, Union, Type, TypeVar, Generic
from app.config.config import get_db_connection
from app.utils.json_responses import (
  success_response,
  created_response,
  not_found_response,
  internal_server_error_response
)

T = TypeVar('T')

class GenericController(Generic[T]):
  def __init__(self, table_name: str, model_class: Type[T]):
    self.table_name = table_name
    self.model_class = model_class
    self.id_column = "id"  # Columna de identificación predeterminada

  def get_all(
    self,
    skip: int = 0,
    limit: int = 10,
    order_by: str = None,
    where_clause: str = None,
    where_params: List[Any] = None
  ) -> JSONResponse:
    try:
      conn = get_db_connection()
      cursor = conn.cursor()

      where_sql = f"WHERE {where_clause}" if where_clause else ""
      order_sql = f"ORDER BY {order_by if order_by else self.id_column}"
      query = (
        f"SELECT * FROM {self.table_name} {where_sql} {order_sql} "
        f"OFFSET ? ROWS FETCH NEXT ? ROWS ONLY"
      )

      params = where_params or []
      params.extend([skip, limit])

      cursor.execute(query, *params)
      columns = [col[0] for col in cursor.description]
      rows = cursor.fetchall()
      conn.close()

      items = [self._map_row_to_model(dict(zip(columns, row))) for row in rows]
      return success_response(data=items)
    except pyodbc.Error as ex:
      return internal_server_error_response("Error de base de datos al realizar la consulta.")
    except Exception as ex:
      return internal_server_error_response("Error inesperado al obtener los datos.")

  def get_by_id(self, item_id: int) -> JSONResponse:
    try:
      conn = get_db_connection()
      cursor = conn.cursor()

      query = f"SELECT * FROM {self.table_name} WHERE {self.id_column} = ?"
      cursor.execute(query, item_id)

      columns = [col[0] for col in cursor.description]
      row = cursor.fetchone()
      conn.close()

      if row:
        item = self._map_row_to_model(dict(zip(columns, row)))
        return success_response(message="Elemento encontrado", data=item)
      return not_found_response("Elemento no encontrado.")
    except pyodbc.Error as ex:
      return internal_server_error_response("Error de base de datos al realizar la consulta.")
    except Exception as ex:
      return internal_server_error_response("Error inesperado al obtener el elemento.")

  def create(self, item_data: Dict[str, Any]) -> JSONResponse:
    try:
      conn = get_db_connection()
      cursor = conn.cursor()

      cols = ", ".join(item_data.keys())
      placeholders = ", ".join(["?"] * len(item_data))
      values = list(item_data.values())

      query = f"INSERT INTO {self.table_name} ({cols}) VALUES ({placeholders})"
      cursor.execute(query, *values)

      cursor.execute("SELECT @@IDENTITY")
      new_id = cursor.fetchone()[0]

      conn.commit()
      conn.close()

      created = {self.id_column: new_id, **item_data}
      model_obj = self._map_row_to_model(created)
      return created_response(message="Elemento creado exitosamente", data=model_obj)
    except pyodbc.Error as ex:
      return internal_server_error_response("Error de base de datos al insertar el elemento.")
    except Exception as ex:
      return internal_server_error_response("Error inesperado al crear el elemento.")

  def update(self, item_id: int, item_data: Dict[str, Any]) -> JSONResponse:
    try:
      conn = get_db_connection()
      cursor = conn.cursor()

      set_sql = ", ".join([f"{k} = ?" for k in item_data.keys()])
      values = list(item_data.values()) + [item_id]

      query = f"UPDATE {self.table_name} SET {set_sql} WHERE {self.id_column} = ?"
      cursor.execute(query, *values)

      affected = cursor.rowcount
      conn.commit()
      conn.close()

      if affected > 0:
        updated = {self.id_column: item_id, **item_data}
        model_obj = self._map_row_to_model(updated)
        return success_response(message="Elemento actualizado exitosamente", data=model_obj)
      return not_found_response("Elemento no encontrado o sin cambios.")
    except pyodbc.Error as ex:
      return internal_server_error_response("Error de base de datos al actualizar el elemento.")
    except Exception as ex:
      return internal_server_error_response("Error inesperado al actualizar el elemento.")

  def delete(self, item_id: int) -> JSONResponse:
    try:
      conn = get_db_connection()
      cursor = conn.cursor()

      query = f"DELETE FROM {self.table_name} WHERE {self.id_column} = ?"
      cursor.execute(query, item_id)

      affected = cursor.rowcount
      conn.commit()
      conn.close()

      if affected > 0:
        return success_response({"item_id": item_id}, message="Elemento eliminado exitosamente")
      return not_found_response("Elemento no encontrado.")
    except pyodbc.Error as ex:
      return internal_server_error_response("Error de base de datos al eliminar el elemento.")
    except Exception as ex:
      return internal_server_error_response("Error inesperado al eliminar el elemento.")

  def _map_row_to_model(self, row_dict: Dict[str, Any]) -> T:
    return self.model_class(**row_dict)
