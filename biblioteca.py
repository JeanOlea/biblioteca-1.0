from database import (
    conectar,
    verificar_id,
    verificar_disponibilidad
)

from utilidades import (
    buscar_por_id
)

from autor import Autor
from libro import Libro
from prestamo import Prestamo
from contextlib import closing

from excepciones import (
    ErrorAgregar,
    ErrorActualizar,
    ErrorEliminar
)


class Biblioteca:

    def __init__(self):
        self.libros = []
        self.autores = []
        self.prestamos = []

    # INICIALIZACIÓN Y CARGA DE DATOS

    def cargar_autores(self):
        with closing(conectar()) as conn:
            with closing(conn.cursor(dictionary=True)) as cursor:

                cursor.execute(
                    """
                    SELECT id, nombre
                    FROM autores ORDER BY id ASC
                    """)

                datos = cursor.fetchall()

                self.autores.clear()

                for dato in datos:
                    autor = Autor(
                        dato["id"],
                        dato["nombre"]
                    )

                    self.autores.append(autor)

    def cargar_libros(self):
        with closing(conectar()) as conn:
            with closing(conn.cursor(dictionary=True)) as cursor:

                cursor.execute("""
                    SELECT id, titulo, autor_id, anio
                    FROM libros ORDER BY id ASC
                """)

                datos = cursor.fetchall()

                self.libros.clear()

                for dato in datos:
                    libro = Libro(
                        dato["id"],
                        dato["titulo"],
                        buscar_por_id(dato["autor_id"], self.autores),
                        dato["anio"]
                    )

                    self.libros.append(libro)

    def cargar_prestamos(self):
        with closing(conectar()) as conn:
            with closing(conn.cursor(dictionary=True)) as cursor:

                cursor.execute("""
                    SELECT id, libro_id, nombre_persona, fecha_prestamo, fecha_devolucion
                    FROM prestamos ORDER BY id ASC
                """)

                datos = cursor.fetchall()

                self.prestamos.clear()

                for dato in datos:
                    prestamo = Prestamo(
                        dato["id"],
                        buscar_por_id(dato["libro_id"], self.libros),
                        dato["nombre_persona"],
                        dato["fecha_prestamo"],
                        dato["fecha_devolucion"]
                    )

                    self.prestamos.append(prestamo)

    # FUNCIONES SOBRE LIBROS

    def agregar_libro(self, new_title, new_author, new_year):

        with closing(conectar()) as conn:
            # Verificar existencia del autor
            if not verificar_id(conn, "autores", new_author):
                raise ErrorAgregar(
                    'No se pudo agregar el libro: '
                    f'El autor con ID "{new_author}" no existe.'
                )

            with closing(conn.cursor()) as cursor:
                try:
                    # Inserción en BD
                    cursor.execute("""
                                    INSERT INTO libros (titulo, autor_id, anio) VALUES (%s, %s, %s)
                                """, (new_title, new_author, new_year))

                    id_libro = cursor.lastrowid

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

            # Buscar autor para el objeto Libro
            autor = buscar_por_id(new_author, self.autores)

            # Creación de objeto Libro para lista
            libro = Libro(
                id_libro,
                new_title,
                autor,
                new_year
            )

            # Inserción en lista
            self.libros.append(libro)

    def actualizar_libro(self, libro_objeto, new_title, new_author, new_year):

        with closing(conectar()) as conn:
            # Comprobar existencia del libro en BD
            dato_libro = verificar_id(conn, "libros", libro_objeto.id)

            if dato_libro is None:
                raise ErrorActualizar(
                    f'El libro con ID {libro_objeto.id} no existe.'
                )

            # Comprobar existencia del autor relacionado en BD
            if not verificar_id(conn, "autores", new_author):
                raise ErrorActualizar(
                    f'El autor con ID "{new_author}" no existe.'
                )

            with closing(conn.cursor()) as cursor:
                try:
                    # Actualización en la BD
                    cursor.execute("""
                            UPDATE libros SET titulo = %s, autor_id = %s, anio = %s WHERE id = %s
                        """, (new_title, new_author, new_year, libro_objeto.id))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Actualización en Lista
                libro_objeto.titulo = new_title
                libro_objeto.autor = buscar_por_id(new_author, self.autores)
                libro_objeto.anio = new_year

    def eliminar_libro(self, libro_objeto):
        with closing(conectar()) as conn:
            # Comprobar existencia del libro en BD
            dato_libro = verificar_id(conn, "libros", libro_objeto.id)

            if dato_libro is None:
                raise ErrorEliminar(
                    f'El libro con ID {libro_objeto.id} no existe'
                )

            with closing(conn.cursor()) as cursor:
                try:
                    # Comprobar existencia de prestamos asociados al libro
                    cursor.execute("""
                                    SELECT 1 FROM prestamos WHERE libro_id = %s LIMIT 1
                                """, (libro_objeto.id,))

                    dato_prestamos = cursor.fetchone()

                    if dato_prestamos:
                        raise ErrorEliminar(
                            'No se puede eliminar libros con prestamos registrados'
                        )

                    # Eliminación de la BD
                    cursor.execute("""
                        DELETE FROM libros WHERE id = %s
                    """, (libro_objeto.id,))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Eliminación en Lista
                self.libros.remove(libro_objeto)

    # FUNCIONES SOBRE AUTORES

    def agregar_autor(self, new_name):

        for autor in self.autores:
            if autor.nombre.lower() == new_name.lower():
                raise ErrorAgregar(
                    'Este autor ya se encuentra registrado'
                )

        with closing(conectar()) as conn:
            with closing(conn.cursor()) as cursor:
                try:
                    # Inserción en Bd
                    cursor.execute("""
                        INSERT INTO autores (nombre) VALUES (%s)
                    """, (new_name,))

                    new_id = cursor.lastrowid

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                nuevo_autor = Autor(
                    new_id,
                    new_name
                )

                # Inserción en Lista
                self.autores.append(nuevo_autor)

    def actualizar_autor(self, autor_objeto, new_name):
        with closing(conectar()) as conn:
            # Comprobar existencia del autor en BD
            dato_autor = verificar_id(conn, "autores", autor_objeto.id)

            if dato_autor is None:
                raise ErrorActualizar(
                    f'El autor con ID "{autor_objeto.id}" no existe'
                )

            # Validar nombre duplicado
            for autor in self.autores:
                if (autor.nombre.lower() == new_name.lower() and autor.id != autor_objeto.id):
                    raise ErrorActualizar(
                        'Ya existe otro autor registrado con este nombre'
                    )

            with closing(conn.cursor()) as cursor:
                try:
                    # Actualización de la BD
                    cursor.execute("""
                        UPDATE autores SET nombre = %s WHERE id = %s
                    """, (new_name, autor_objeto.id))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Actualización de la lista
                autor_objeto.nombre = new_name

    def eliminar_autor(self, autor_objeto):
        with closing(conectar()) as conn:
            # Comprobar existencia del autor en BD
            dato_autor = verificar_id(conn, "autores", autor_objeto.id)

            if dato_autor is None:
                raise ErrorEliminar(
                    f'El autor con ID "{autor_objeto.id}" no existe'
                )

            with closing(conn.cursor()) as cursor:
                try:
                    # Comprobar existencia de libros del autor
                    cursor.execute("""
                        SELECT 1 FROM libros WHERE autor_id = %s
                    """, (autor_objeto.id,))

                    dato_libros = cursor.fetchall()

                    if dato_libros:
                        raise ErrorEliminar(
                            'No se puede eliminar autores con libros registrados'
                        )

                    # Eliminación de la BD
                    cursor.execute("""
                        DELETE FROM autores WHERE id = %s
                    """, (autor_objeto.id,))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Eliminación de la lista
                self.autores.remove(autor_objeto)

    # FUNCIONES SOBRE PRESTAMOS

    def agregar_prestamo(self, new_libro_id, new_name_person, new_date):
        with closing(conectar()) as conn:
            libro = verificar_id(conn, "libros", new_libro_id)

            if libro is None:
                raise ErrorAgregar(
                    f'El libro con ID {new_libro_id} no existe'
                )

            if verificar_disponibilidad(conn, new_libro_id):
                raise ErrorAgregar(
                    f'El libro con ID "{new_libro_id}" no esta disponible para prestar'
                )

            with closing(conn.cursor()) as cursor:
                try:
                    # Inserción en BD
                    cursor.execute(
                        """
                        INSERT 
                        INTO prestamos (libro_id, nombre_persona, fecha_prestamo) 
                        VALUES (%s, %s, %s)
                        """,
                        (new_libro_id, new_name_person, new_date))

                    new_id = cursor.lastrowid

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                prestamo = Prestamo(
                    new_id,
                    buscar_por_id(new_libro_id, self.libros),
                    new_name_person,
                    new_date,
                    None
                )

                # Inserción en lista
                self.prestamos.append(prestamo)

    def devolver_prestamo(self, prestamo_objeto, new_date):
        with closing(conectar()) as conn:
            with closing(conn.cursor(dictionary=True)) as cursor:
                try:
                    # Comprobar existencia del prestamo en BD
                    cursor.execute("""
                        SELECT fecha_devolucion FROM prestamos WHERE id = %s
                    """, (prestamo_objeto.id,))

                    old_prestamo = cursor.fetchone()

                    if old_prestamo is None:
                        raise ErrorActualizar(
                            'El préstamo ingresado no existe.'
                        )

                    # Comprobar estado del prestamo
                    if old_prestamo["fecha_devolucion"] is not None:
                        raise ErrorActualizar(
                            'Este préstamo ya fue devuelto.'
                        )

                    # Comprobar existencia del libro asociado al prestamo
                    if prestamo_objeto.libro is None:
                        raise ErrorActualizar(
                            'El libro asociado al préstamo no existe.'
                        )

                    # Modificación en la BD
                    cursor.execute("""
                        UPDATE prestamos SET fecha_devolucion = %s WHERE id = %s
                    """, (new_date, prestamo_objeto.id))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Modificación en la lista
                prestamo_objeto.fecha_devolucion = new_date

    def eliminar_prestamo(self, prestamo_objeto):
        with closing(conectar()) as conn:

            # Comprabar existencia de prestamo en BD
            dato_prestamo = verificar_id(conn, "prestamos", prestamo_objeto.id)

            if dato_prestamo is None:
                raise ErrorEliminar(
                    f'El prestamo con ID "{prestamo_objeto.id}" no existe.'
                )

            if dato_prestamo["fecha_devolucion"] is None:
                raise ErrorEliminar(
                    f'El prestamo con ID "{prestamo_objeto.id}" no ha sido devuelto.'
                )

            with closing(conn.cursor()) as cursor:
                try:

                    # Eliminación en BD
                    cursor.execute("""
                        DELETE FROM prestamos WHERE id = %s
                    """, (prestamo_objeto.id,))

                    conn.commit()

                except Exception:
                    conn.rollback()
                    raise

                # Eliminación en lista
                self.prestamos.remove(prestamo_objeto)
