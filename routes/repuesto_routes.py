from flasgger import swag_from
from flask import jsonify, request

from docs import doc
from routes.base_routes import crear_blueprint

CAMPOS = {"nombre": "string", "precio": "number", "stock": "integer"}


def crear(service):
    bp = crear_blueprint("repuestos", service, CAMPOS)

    @bp.get("/bajo-stock")
    @swag_from(doc("repuestos", "Repuestos con stock igual o menor al límite", query=["limite"], lista=True))
    def bajo_stock():
        return jsonify(service.bajo_stock(request.args.get("limite", 10, type=int)))

    @bp.get("/<int:id>/servicios")
    @swag_from(doc("repuestos", "Servicios donde se usó un repuesto", path=["id"], lista=True,
                   codigos=(200, 404)))
    def servicios(id):
        return jsonify(service.relacionado(id, "servicios"))

    return bp
