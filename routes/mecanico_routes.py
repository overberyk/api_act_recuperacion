from flasgger import swag_from
from flask import jsonify

from docs import doc
from routes.base_routes import crear_blueprint

CAMPOS = {"nombre": "string", "especialidad": "string", "telefono": "string", "activo": "boolean"}


def crear(service):
    bp = crear_blueprint("mecanicos", service, CAMPOS)

    @bp.get("/<int:id>/servicios")
    @swag_from(doc("mecanicos", "Servicios asignados a un mecánico", path=["id"], lista=True,
                   codigos=(200, 404)))
    def servicios(id):
        return jsonify(service.relacionado(id, "servicios"))

    return bp
