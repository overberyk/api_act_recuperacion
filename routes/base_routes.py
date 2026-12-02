from flasgger import swag_from
from flask import Blueprint, jsonify, request

from docs import doc, esquema


def cuerpo():
    return request.get_json(force=True, silent=True) or {}


def crear_blueprint(nombre, service, campos):
    bp = Blueprint(nombre, __name__, url_prefix=f"/{nombre}")
    schema = esquema(campos)

    @bp.get("")
    @swag_from(doc(nombre, f"Listar {nombre}", lista=True))
    def listar():
        return jsonify(service.listar())

    @bp.get("/<int:id>")
    @swag_from(doc(nombre, f"Consultar un registro de {nombre}", path=["id"], codigos=(200, 404)))
    def obtener(id):
        return jsonify(service.obtener(id))

    @bp.post("")
    @swag_from(doc(nombre, f"Crear registro en {nombre}", body=schema, codigos=(201, 400, 404, 409)))
    def crear():
        return jsonify(service.crear(cuerpo())), 201

    @bp.put("/<int:id>")
    @swag_from(doc(nombre, f"Actualizar registro de {nombre}", path=["id"], body=schema,
                   codigos=(200, 400, 404, 409)))
    def actualizar(id):
        return jsonify(service.actualizar(id, cuerpo()))

    @bp.delete("/<int:id>")
    @swag_from(doc(nombre, f"Eliminar registro de {nombre}", path=["id"], codigos=(204, 400, 404, 409)))
    def eliminar(id):
        service.eliminar(id)
        return "", 204

    return bp
