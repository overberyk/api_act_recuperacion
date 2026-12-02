from flasgger import swag_from
from flask import jsonify

from docs import doc
from routes.base_routes import crear_blueprint

CAMPOS = {"placa": "string", "marca": "string", "modelo": "string", "anio": "integer",
          "cliente_id": "integer"}


def crear(service):
    bp = crear_blueprint("motocicletas", service, CAMPOS)

    @bp.get("/con-pendientes")
    @swag_from(doc("motocicletas", "Motocicletas con servicios pendientes", lista=True))
    def con_pendientes():
        return jsonify(service.con_pendientes())

    @bp.get("/<int:id>/servicios")
    @swag_from(doc("motocicletas", "Historial de servicios de una motocicleta", path=["id"], lista=True,
                   codigos=(200, 404)))
    def servicios(id):
        return jsonify(service.relacionado(id, "servicios"))

    return bp
