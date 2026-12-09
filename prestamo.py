class Prestamo:

    def __init__(self, id, libro, nombre_persona, fecha_prestamo, fecha_devolucion):
        self.id = id
        self.libro = libro
        self.nombre_persona = nombre_persona
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion

    def mostrar(self):
        fecha_devolucion = self.fecha_devolucion or 'SIN DEVOLVER'

        print(
            f'{self.id}) "{self.libro.titulo}" '
            f'prestado a "{self.nombre_persona}" '
            f'({self.fecha_prestamo} - {fecha_devolucion})'
        )
