from contextlib import closing
from database import conectar

with closing(conectar()) as conn:
    with closing(conn.cursor(dictionary=True)) as cursor:
        cursor.execute("SELECT * FROM autores")

        autores = cursor.fetchall()

        for autor in autores:
            print(autor)
