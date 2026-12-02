from flasgger import swag_from
from flask import jsonify

from docs import doc
from routes.base_routes import crear_blueprint

CAMPOS = {"nombre": "string", "cedula": "string", "telefono": "string", "email": "string"}


def crear(service):
    bp = crear_blueprint("clientes", service, CAMPOS)

    @bp.get("/<int:id>/motos")
    @swag_from(doc("clientes", "Motocicletas de un cliente", path=["id"], lista=True, codigos=(200, 404)))
    def motos(id):
        return jsonify(service.relacionado(id, "motos"))

    @bp.get("/<int:id>/servicios")
    @swag_from(doc("clientes", "Historial de mantenimiento de un cliente", path=["id"], lista=True,
                   codigos=(200, 404)))
    def servicios(id):
        return jsonify(service.relacionado(id, "servicios"))

    return bp
