def buscar_por_id(id_buscado, lista):
    for objeto in lista:
        if objeto.id == id_buscado:
            return objeto

    return None


def buscar_por_nombre(lista, atributo, termino):

    resultados_encontrados = []

    for objeto in lista:
        valor = getattr(objeto, atributo)

        if termino.lower() in valor.lower():
            resultados_encontrados.append(objeto)

    return resultados_encontrados
