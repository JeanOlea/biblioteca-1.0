INSERT INTO
    autores (nombre)
VALUES ("Frank Herbert"),
    ("Ray Bradbury"),
    ("George Orwell"),
    ("George R. R. Martin"),
    ("Jane Austen"),
    ("George Sand");

INSERT INTO
    libros (titulo, autor_id, anio)
VALUES ("Dune", 1, 1965),
    ("Fahrenheit 451", 2, 1953),
    ("Crónicas Marcianas", 2, 1950),
    ("1984", 3, 1949),
    ("Juego de tronos", 4, 1996),
    ("Choque de reyes", 4, 1998),
    ("El mesías de Dune", 1, 1969);

INSERT INTO
    prestamos (
        libro_id,
        nombre_persona,
        fecha_prestamo
    )
VALUES (
        2,
        'Juanito Perez',
        '2026-07-29'
    );