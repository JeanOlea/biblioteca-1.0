# Sistema de Biblioteca 1.0

Aplicación de consola desarrollada en Python para administrar autores, libros y préstamos, utilizando MySQL como base de datos.

## Funcionalidades

### Autores
- Listar autores.
- Registrar nuevos autores.
- Buscar por nombre.
- Actualizar información.
- Eliminar autores, evitando la eliminación cuando tienen libros asociados.

### Libros
- Listar libros y sus autores.
- Añadir libros.
- Buscar por título.
- Actualizar título, autor y año.
- Eliminar libros, bloqueando la operación cuando existen préstamos registrados.

### Préstamos
- Consultar el historial.
- Generar préstamos de libros disponibles.
- Buscar préstamos por nombre de persona.
- Registrar devoluciones.
- Evitar un segundo préstamo activo para el mismo libro.
- Impedir eliminar préstamos que aún no han sido devueltos.
- Permitir eliminar préstamos devueltos.

### Validaciones y manejo de errores
- Validación de entradas numéricas y texto obligatorio.
- Reintento de campos de texto vacíos.
- Confirmación antes de operaciones destructivas.
- Excepciones específicas para agregar, actualizar y eliminar.
- Registro de errores en un archivo rotativo.

## Tecnologías

- Python 3.10 o superior (se utiliza `match/case`).
- MySQL.
- `mysql-connector-python`.
- `python-dotenv`.
- `prompt-toolkit`

## Requisitos previos

1. Tener Python 3.10+ instalado.
2. Disponer de un servidor MySQL accesible.
3. Crear la base de datos y las tablas que utiliza la aplicación.
4. Contar con un usuario MySQL con permisos de lectura y escritura.

## Instalación

Clona el repositorio y entra en el directorio:

```powershell
git clone https://github.com/JeanOlea/biblioteca-1.0.git
cd biblioteca-1.0
```

Crea y activa un entorno virtual:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\\Scripts\\activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Instala las dependencias

```bash
python -m pip install -r requirements.txt   
```

## Base de datos

Antes de ejecutar el programa, es necesario preparar la base de datos y configurar las variables de entorno.

La aplicación espera estas tablas y columnas:

| Tabla | Columnas utilizadas |
|---|---|
| `autores` | `id`, `nombre` |
| `libros` | `id`, `titulo`, `autor_id`, `anio` |
| `prestamos` | `id`, `libro_id`, `nombre_persona`, `fecha_prestamo`, `fecha_devolucion` |

> [!NOTE]
> Relaciones conceptuales:
> - Un autor puede estar asociado a varios libros.
> - Cada libro referencia a un autor.
> - Los préstamos se relacionan con un libro.
> - `fecha_devolucion` nula representa un préstamo pendiente.

Importa el archivo `recuperacion_schema.sql` en tu gestor de bases de datos MySQL.

> [!WARNING]
> Ejecutar este script elimina las tablas existentes y las recrea.
> Podrías perder los datos almacenados.

> [!TIP]
> Una vez importado `recuperacion_schema.sql`, puedes ejecutar el script `recuperacion_seed.sql` que contiene registros de prueba para autores, libros y préstamos, que permiten explorar las funcionalidades de la aplicación.

## Configuración

La aplicación carga las variables de conexión desde un archivo `.env`.

Crea `.env` en la raíz del proyecto con la siguiente información:

```dotenv
DB_HOST=tu_localhost
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_NAME=biblioteca
```

Ajusta los valores a tu instalación local de MySQL.

> [!CAUTION]
> El archivo `.env` contiene credenciales privadas que no deben compartirse.

## Ejecución

Desde la raíz del proyecto ejecuta:

```bash
python main.py
```

El menú agrupa las operaciones de autores, libros y préstamos. La opción `0` permite salir.

![Menú principal](screenshots/menu_principal.png)

## Estructura del proyecto

La organización modular esperada es similar a:

```text
Biblioteca/
├── main.py
├── biblioteca.py
├── database.py
├── validaciones.py
├── utilidades.py
├── excepciones.py
├── config.py
├── autor.py
├── libro.py
├── prestamo.py
├── requirements.txt
├── biblioteca.log
└── screenshots/
    └── menu_principal.png
```

## Registro de errores

Los errores se registran en `biblioteca.log` (generado durante la ejecución) mediante `RotatingFileHandler`. La configuración actual rota el archivo al alcanzar aproximadamente 1 MB y conserva hasta tres respaldos.

## Autor

Desarrollado por [JeanOlea](https://github.com/JeanOlea).

**Versión 1.0**

Proyecto educativo de consola para practicar Python, programación orientada a objetos, CRUD, persistencia MySQL, validaciones, excepciones y organización modular.