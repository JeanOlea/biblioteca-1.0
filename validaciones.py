from config import ANCHO
from prompt_toolkit import prompt


def pedir_texto(mensaje, texto_default="", obligatorio=True):
    while True:
        texto = prompt(mensaje, default=texto_default).strip()

        if not texto:
            if obligatorio:
                print(
                    f"{'-' * ANCHO}\n"
                    f"{'Este campo no puede quedar vacío.':^{ANCHO}}\n"
                    f"{'-' * ANCHO}"
                )
                continue

            return None

        return texto


def pedir_numero(mensaje, numero_default=None, obligatorio=True, min=None, max=None):
    while True:
        texto = prompt(
            mensaje,
            default=str(numero_default) if numero_default is not None else ""
        ).strip()

        if not texto:
            if obligatorio:
                print(
                    f"{'-' * ANCHO}\n"
                    f"{'Este campo no puede quedar vacío.':^{ANCHO}}\n"
                    f"{'-' * ANCHO}"
                )
                continue

            return None

        try:
            numero = int(texto)

        except ValueError:
            print(
                f"{'-' * ANCHO}\n"
                f"{'Este campo solo acepta números enteros.':^{ANCHO}}\n"
                f"{'-' * ANCHO}"
            )
            continue

        if min is not None and numero < min:
            print(
                f"{'-' * ANCHO}\n"
                f"{f'El número debe ser mayor o igual a {min}.':^{ANCHO}}\n"
                f"{'-' * ANCHO}"
            )
            continue

        if max is not None and numero > max:
            print(
                f"{'-' * ANCHO}\n"
                f"{f'El número debe ser menor o igual a {max}.':^{ANCHO}}\n"
                f"{'-' * ANCHO}"
            )
            continue

        return numero


def confirmar(mensaje):
    while True:
        option = input(mensaje).strip().lower()

        match option:
            case "yes" | "y" | "si" | "sí" | "s":
                return True

            case "no" | "n":
                return False

            case _:
                print(
                    f"{'-' * ANCHO}\n"
                    f"{'=== Escriba "s" para confirmar o "n" para cancelar la operación ==='.center(ANCHO)}\n"
                    f"{'-' * ANCHO}"
                )
                continue
