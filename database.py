from contextlib import contextmanager

import mysql.connector

from config import DB_CONFIG


@contextmanager
def db_cursor():
    conexion = mysql.connector.connect(**DB_CONFIG)
    cursor = conexion.cursor(dictionary=True)
    try:
        yield cursor
        conexion.commit()
    except Exception:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()
