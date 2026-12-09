import mysql.connector
import os

from pathlib import Path
from dotenv import load_dotenv


load_dotenv(Path(__file__).parent / ".env")
# db_file = Path(__file__).parent / 'recuperacion.db'
schema_file = Path(__file__).parent / 'recuperacion_schema.sql'
seed_file = Path(__file__).parent / 'recuperacion_seed.sql'


def conectar():
    variables = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")

    faltantes = [
        variable for variable in variables
        if not os.getenv(variable)
    ]

    if faltantes:
        raise RuntimeError(
            f"Faltan variables de configuración: {', '.join(faltantes)}"
        )

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def verificar_id(conn, table_name, id):

    if table_name not in ("autores", "libros", "prestamos"):
        raise ValueError("Tabla no permitida.")

    cursor = conn.cursor(dictionary=True)

    try:

        cursor.execute(
            f'''
            SELECT *
            FROM {table_name} 
            WHERE id = %s
            ''',
            (id,))

        datos = cursor.fetchone()

    finally:
        cursor.close()

    return datos


def verificar_disponibilidad(conn, id_libro_prestamos, id_prestamo=None):

    cursor = conn.cursor(dictionary=True)

    try:
        if id_prestamo is not None:

            cursor.execute(
                '''
                SELECT 1
                FROM prestamos 
                WHERE libro_id = %s 
                AND 
                fecha_devolucion IS NULL 
                AND 
                id != %s
                ''',
                (id_libro_prestamos, id_prestamo)
            )

        else:

            cursor.execute(
                '''
                SELECT 1
                FROM prestamos 
                WHERE libro_id = %s 
                AND 
                fecha_devolucion IS NULL
                ''',
                (id_libro_prestamos,)
            )

        datos = cursor.fetchone()

    finally:
        cursor.close()

    return datos
