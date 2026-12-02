RESPUESTAS = {
    200: "Operación exitosa",
    201: "Registro creado",
    204: "Registro eliminado",
    400: "Datos inválidos o regla de negocio incumplida",
    404: "Registro no encontrado",
    409: "Conflicto con restricciones de la base de datos",
}
ERROR = {"type": "object", "properties": {"error": {"type": "string"}}}


def esquema(campos):
    propiedades = {nombre: {"type": tipo} for nombre, tipo in campos.items()}
    return {"type": "object", "required": list(campos), "properties": propiedades}


def doc(tag, resumen, path=(), query=(), body=None, lista=False, codigos=(200,)):
    parametros = [{"name": n, "in": "path", "type": "integer", "required": True} for n in path]
    parametros += [{"name": n, "in": "query", "type": "string", "required": True} for n in query]
    parametros += [{"name": "body", "in": "body", "required": True, "schema": body}] if body else []
    salida = {"type": "array", "items": {"type": "object"}} if lista else {"type": "object"}
    respuestas = {
        str(c): {"description": RESPUESTAS[c], "schema": salida if c < 300 else ERROR}
        for c in codigos
    }
    return {"tags": [tag], "summary": resumen, "parameters": parametros, "responses": respuestas}
