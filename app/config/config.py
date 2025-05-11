import os
import pyodbc

# Configuración
DB_CONFIG = {
    "server": os.environ.get("SERVER"),
    "database": os.environ.get("DATABASE"),
    "username": os.environ.get("USERNAME"),
    "password": os.environ.get("PASSWORD"),
    "driver": "{ODBC Driver 17 for SQL Server}",
}

# Función para obtener la conexión
def get_db_connection():
    conn_str = (
        f'DRIVER={DB_CONFIG["driver"]};'
        f'SERVER={DB_CONFIG["server"]};'
        f'DATABASE={DB_CONFIG["database"]};'
        f'UID={DB_CONFIG["username"]};'
        f'PWD={DB_CONFIG["password"]};'
    )
    return pyodbc.connect(conn_str)

# Función para testear conexión
def test_connection():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT DB_NAME()")
        db_name = cursor.fetchone()[0]
        conn.close()
        return {"ok": True, "database": db_name}
    except pyodbc.Error as ex:
        print(f"Error al conectar a la base de datos: {ex}")
        return {"ok": False, "error": str(ex)}
