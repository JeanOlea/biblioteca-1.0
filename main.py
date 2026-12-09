from datetime import datetime
from biblioteca import Biblioteca
from config import ANCHO
from pathlib import Path
from logging.handlers import RotatingFileHandler
import mysql.connector
import logging
import os

from validaciones import (
    pedir_numero,
    pedir_texto,
    confirmar
)

from utilidades import (
    buscar_por_id,
    buscar_por_nombre
)

from excepciones import (
    ErrorAgregar,
    ErrorActualizar,
    ErrorEliminar
)

RUTA_LOG = Path(__file__).parent / "biblioteca.log"

logger = logging.getLogger()

logger.setLevel(logging.ERROR)

handler = RotatingFileHandler(
    RUTA_LOG,
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)

handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
)

logger.addHandler(handler)


def mostrar_lista(resultados):
    if resultados:
        for resultado in resultados:
            resultado.mostrar()
    else:
        print('-' * ANCHO)
        print('No se han encontrado datos relacionados'.center(ANCHO))


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def main():

    def mensaje_final(mensaje):
        print(mensaje)
        input('\nPresione Enter para continuar...')
        limpiar_pantalla()

    def mensaje_exito(texto):
        print(
            f"{'-' * ANCHO}\n"
            f"{f'=== ¡{texto} con éxito! ===':^{ANCHO}}\n"
            f"{'-' * ANCHO}"
        )
        input('\nPresione Enter para continuar...')
        limpiar_pantalla()

    def mensaje_error(texto, e):
        logger.error(
            "Error al %s: %s",
            texto,
            e,
            exc_info=(type(e), e, e.__traceback__)
        )

        print(
            f"{'-' * ANCHO}\n"
            f"{f'=== No se pudo {texto} ===':^{ANCHO}}\n"
            f"{str(e):^{ANCHO}}\n"
            f"{'-' * ANCHO}"
        )

        input('\nPresione Enter para continuar...')
        limpiar_pantalla()

    no_mensaje = f"{'-' * ANCHO}\n" f"{'=== Operación cancelada ==='.center(ANCHO)}\n" f"{'-' * ANCHO}"

    no_encontrado_mensaje = f"{'-' * ANCHO}\n" f"{'=== El objeto buscado no existe ==='.center(ANCHO)}\n" f"{'-' * ANCHO}"

    biblioteca = Biblioteca()

    try:
        biblioteca.cargar_autores()
        biblioteca.cargar_libros()
        biblioteca.cargar_prestamos()

    except (mysql.connector.Error, RuntimeError) as e:
        mensaje_error("conectar o cargar la biblioteca", e)
        return
    while True:
        try:
            print('-' * ANCHO)
            print('=== MENÚ PRINCIPAL (SISTEMA BIBLIOTECA 1.0) ==='.center(ANCHO))
            print(f'{"👤 AUTORES":<32} {"📚 LIBROS":<39}  {"🧾 PRESTAMOS"}')
            print(f'{"1.  Mostrar":<32} {"6.   Listar":<39} {"11.  Historial"}')
            print(
                f'{"2.  Ingresar nuevo":<32} {"7.   Añadir nuevo":<39} {"12.  Generar nuevo"}')
            print(
                f'{"3.  Buscar (nombre)":<32} {"8.   Buscar (título)":<39} {"13.  Buscar (nombre)"}')
            print(f'{"4.  Actualizar":<32} {"9.   Actualizar":<39} {"14.  Devolver"}')
            print(f'{"5.  Eliminar":<32} {"10.  Eliminar":<39} {"15.  Eliminar"}')
            print('🔚 Para salir presione 0 🔚'.center(ANCHO))
            print('-' * ANCHO)
            option = pedir_numero('Ingrese la opción para continuar: ')
            print('-' * ANCHO)
            match option:

                case 0:
                    print('Gracias por su atención.'.center(ANCHO))
                    print('-' * ANCHO)
                    break
                case 1:
                    print('=== 1° LISTA DE AUTORES ==='.center(ANCHO))
                    mostrar_lista(biblioteca.autores)
                    mensaje_final('-' * ANCHO)
                case 2:
                    print('=== 2° INGRESAR NUEVO AUTOR ==='.center(ANCHO))
                    nombre = pedir_texto('Ingrese el nombre del autor: ')

                    try:
                        biblioteca.agregar_autor(nombre)
                        mensaje_exito('Autor ingresado')
                    except ErrorAgregar as e:
                        mensaje_error('agregar el autor', e)
                case 3:
                    print('=== 3° BUSQUEDA DE AUTOR ==='.center(ANCHO))
                    search_name = pedir_texto('Ingrese el nombre a buscar: ')
                    search_results = buscar_por_nombre(
                        biblioteca.autores,
                        "nombre",
                        search_name
                    )

                    mostrar_lista(search_results)
                    mensaje_final(
                        f"{'-' * ANCHO}\n"
                        f"{f'=== {len(search_results)} resultado(s) ==='.center(
                            ANCHO)}\n"
                        f"{'-' * ANCHO}"
                    )
                case 4:
                    print('=== 4° ACTUALIZACIÓN DE AUTOR ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del autor: ')

                    # Comprobar existencia del autor en lista
                    autor = buscar_por_id(search_id, biblioteca.autores)

                    if autor is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Confirmar actualización
                    if confirmar(f'¿Desea actualizar a "{autor.nombre}"? (s/n): '):
                        nuevo_nombre = pedir_texto(
                            'Ingrese el nuevo nombre del autor: ',
                            autor.nombre
                        )
                        # Actualizar
                        try:
                            biblioteca.actualizar_autor(autor, nuevo_nombre)
                            mensaje_exito("Autor actualizado")
                        except ErrorActualizar as e:
                            mensaje_error('actualizar el autor', e)
                    else:
                        mensaje_final(no_mensaje)

                case 5:
                    print('=== 5° ELIMINACIÓN DE AUTOR ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del autor: ')

                    # Comprobar existencia del autor en lista
                    autor = buscar_por_id(search_id, biblioteca.autores)

                    if autor is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Confirmar eliminación
                    if confirmar(f'¿Desea eliminar a "{autor.nombre}"? (s/n): '):

                        # Eliminar
                        try:
                            biblioteca.eliminar_autor(autor)
                            mensaje_exito("Autor eliminado")
                        except ErrorEliminar as e:
                            mensaje_error('eliminar el autor', e)
                    else:
                        mensaje_final(no_mensaje)

                case 6:
                    print('=== 6° LISTA DE LIBROS ==='.center(ANCHO))
                    mostrar_lista(biblioteca.libros)
                    mensaje_final('-' * ANCHO)
                case 7:
                    print('=== 7° AÑADIR NUEVO LIBRO ==='.center(ANCHO))
                    titulo = pedir_texto('Ingrese el título del libro: ')
                    autor = pedir_numero('Ingrese el ID del autor del libro: ')
                    anio = pedir_numero(
                        'Ingrese el año de lanzamiento del libro: ',
                        min=1,
                        max=datetime.now().year)
                    try:
                        biblioteca.agregar_libro(titulo, autor, anio)
                        mensaje_exito("Libro añadido")
                    except ErrorAgregar as e:
                        mensaje_error('agregar el libro', e)
                case 8:
                    print('=== 8° BUSQUEDA DE LIBRO ==='.center(ANCHO))
                    search_name = pedir_texto('Ingrese el título a buscar: ')
                    search_results = buscar_por_nombre(
                        biblioteca.libros,
                        "titulo",
                        search_name
                    )

                    mostrar_lista(search_results)
                    mensaje_final(
                        f"{'-' * ANCHO}\n"
                        f"{f'=== {len(search_results)} resultado(s) ==='.center(
                            ANCHO)}\n"
                        f"{'-' * ANCHO}"
                    )
                case 9:
                    print('=== 9° ACTUALIZACIÓN DE LIBRO ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del libro: ')

                    # Comprobar existencia del libro en lista
                    libro = buscar_por_id(search_id, biblioteca.libros)

                    if libro is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Confirmar actualización
                    if confirmar(f'¿Desea actualizar "{libro.titulo}"? (s/n): '):
                        nuevo_titulo = pedir_texto(
                            'Ingrese el nuevo título del libro: ',
                            libro.titulo
                        )
                        nuevo_autor = pedir_numero(
                            'Ingrese el ID del nuevo autor del libro: ',
                            libro.autor.id
                        )
                        nuevo_anio = pedir_numero(
                            'Ingrese el año de lanzamiento del libro: ',
                            libro.anio,
                            min=1,
                            max=datetime.now().year)
                        try:
                            biblioteca.actualizar_libro(
                                libro, nuevo_titulo, nuevo_autor, nuevo_anio)
                            mensaje_exito("Libro actualizado")
                        except ErrorActualizar as e:
                            mensaje_error('actualizar el libro', e)
                    else:
                        mensaje_final(no_mensaje)

                case 10:
                    print('=== 10° ELIMINACIÓN DE LIBRO ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del libro: ')

                    # Comprobar existencia de libro en lista
                    libro = buscar_por_id(search_id, biblioteca.libros)

                    if libro is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Confirmar eliminación
                    if confirmar(f'¿Desea eliminar "{libro.titulo}"? (s/n): '):

                        # Eliminar
                        try:
                            biblioteca.eliminar_libro(libro)
                            mensaje_exito("Libro eliminado")
                        except ErrorEliminar as e:
                            mensaje_error('eliminar el libro', e)
                    else:
                        mensaje_final(no_mensaje)

                case 11:
                    print('=== 11° LISTA DE PRESTAMOS ==='.center(ANCHO))
                    mostrar_lista(biblioteca.prestamos)
                    mensaje_final('-' * ANCHO)
                case 12:
                    print('=== 12° GENERAR NUEVO PRESTAMO ==='.center(ANCHO))
                    libro_id = pedir_numero(
                        'Ingrese el ID del libro a prestar: ')

                    # Comprobar existencia de libro en lista
                    libro = buscar_por_id(libro_id, biblioteca.libros)

                    if libro is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    persona = pedir_texto(
                        'Ingrese el nombre de la persona que recibirá el libro: ')
                    fecha = datetime.now().date().isoformat()
                    try:
                        biblioteca.agregar_prestamo(libro_id, persona, fecha)
                        mensaje_exito("Préstamo generado")
                    except ErrorAgregar as e:
                        mensaje_error('registrar el prestamo', e)
                case 13:
                    print('=== 13° BUSQUEDA DE PRÉSTAMO ==='.center(ANCHO))
                    search_name = pedir_texto(
                        'Ingrese el nombre asociado al prestamo: ')
                    search_results = buscar_por_nombre(
                        biblioteca.prestamos,
                        "nombre_persona",
                        search_name
                    )
                    mostrar_lista(search_results)
                    mensaje_final(
                        f"{'-' * ANCHO}\n"
                        f"{f'=== {len(search_results)} resultado(s) ==='.center(
                            ANCHO)}\n"
                        f"{'-' * ANCHO}"
                    )
                case 14:
                    print('=== 14° DEVOLUCIÓN DE PRÉSTAMO ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del prestamo: ')

                    # Comprobar existencia del prestamo en lista
                    prestamo = buscar_por_id(search_id, biblioteca.prestamos)

                    if prestamo is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Comprobar estado del prestamo
                    if prestamo.fecha_devolucion is not None:
                        mensaje_final(
                            f"{'-' * ANCHO}\n"
                            f"{f'=== Este préstamo ya fue devuelto el {prestamo.fecha_devolucion} ===':^{
                                ANCHO}}\n"
                            f"{'-' * ANCHO}"
                        )
                        continue

                    # Confirmar devolucion
                    if confirmar(f'¿Desea devolver "{prestamo.libro.titulo}" pedido por "{prestamo.nombre_persona}"? (s/n): '):
                        fecha_devolucion = datetime.now().date().isoformat()

                        try:
                            biblioteca.devolver_prestamo(
                                prestamo, fecha_devolucion)
                            mensaje_exito("Préstamo devuelto")
                        except ErrorActualizar as e:
                            mensaje_error('devolver el prestamo', e)
                    else:
                        mensaje_final(no_mensaje)

                case 15:
                    print('=== 15° ELIMINACIÓN DE PRÉSTAMO ==='.center(ANCHO))
                    search_id = pedir_numero('Ingrese el ID del prestamo: ')

                    # Comprobar existencia de prestamo en lista
                    prestamo = buscar_por_id(search_id, biblioteca.prestamos)

                    if prestamo is None:
                        mensaje_final(no_encontrado_mensaje)
                        continue

                    # Confirmar eliminación
                    if confirmar(f'¿Desea eliminar el prestamo de "{prestamo.libro.titulo}" a "{prestamo.nombre_persona}" con fecha ({prestamo.fecha_prestamo})? (s/n): '):
                        # Eliminar
                        try:
                            biblioteca.eliminar_prestamo(prestamo)
                            mensaje_exito("Préstamo eliminado")
                        except ErrorEliminar as e:
                            mensaje_error('eliminar el prestamo', e)
                    else:
                        mensaje_final(no_mensaje)

                case _:
                    raise ValueError('Opción fuera de rango.'.center(ANCHO))

        except ValueError as e:
            print(e)
            print('-' * ANCHO)
            input('Presione Enter para continuar... ')
            limpiar_pantalla()
            continue

        except mysql.connector.Error as e:
            mensaje_error("ejecutar la operación en la base de datos", e)
            continue

        except Exception as e:
            mensaje_error("ejecutar la operación", e)
            continue


if __name__ == "__main__":
    main()
