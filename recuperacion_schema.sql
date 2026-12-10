CREATE DATABASE IF NOT EXISTS biblioteca;

USE biblioteca;

DROP TABLE IF EXISTS prestamos;

DROP TABLE IF EXISTS libros;

DROP TABLE IF EXISTS autores;

CREATE TABLE autores (
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE libros (
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    titulo VARCHAR(200) NOT NULL,
    autor_id INT NOT NULL,
    anio INT NOT NULL CHECK (anio BETWEEN 1 AND 9999),
    FOREIGN KEY (autor_id) REFERENCES autores (id)
);

CREATE TABLE prestamos (
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    libro_id INT NOT NULL,
    nombre_persona VARCHAR(100) NOT NULL,
    fecha_prestamo DATE DEFAULT(CURRENT_DATE),
    fecha_devolucion DATE DEFAULT NULL,
    FOREIGN KEY (libro_id) REFERENCES libros (id)
);