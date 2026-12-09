class Libro:

    def __init__(self, id, titulo, autor, anio):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def mostrar(self):
        print(
            f'{self.id}) "{self.titulo}" '
            f'por "{self.autor.nombre}" ({self.anio})'
        )
