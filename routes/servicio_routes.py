from flasgger import swag_from
from flask import jsonify, request

from docs import doc, esquema
from routes.base_routes import crear_blueprint, cuerpo

CAMPOS = {"descripcion": "string", "fecha": "string", "estado": "string", "costo_mano_obra": "number",
          "moto_id": "integer", "mecanico_id": "integer"}
ASIGNACION = esquema({"repuesto_id": "integer", "cantidad": "integer"})


def crear(service):
    bp = crear_blueprint("servicios", service, CAMPOS)

    @bp.get("/pendientes")
    @swag_from(doc("servicios", "Servicios pendientes de atención", lista=True))
    def pendientes():
        return jsonify(service.pendientes())

    @bp.get("/periodo")
    @swag_from(doc("servicios", "Servicios realizados en un período (AAAA-MM-DD)", query=["desde", "hasta"],
                   lista=True, codigos=(200, 400)))
    def periodo():
        return jsonify(service.por_periodo(request.args["desde"], request.args["hasta"]))

    @bp.get("/<int:id>/repuestos")
    @swag_from(doc("servicios", "Repuestos utilizados en un servicio", path=["id"], lista=True,
                   codigos=(200, 404)))
    def repuestos(id):
        return jsonify(service.relacionado(id, "repuestos"))

    @bp.post("/<int:id>/repuestos")
    @swag_from(doc("servicios", "Asignar repuesto a un servicio y descontar stock", path=["id"],
                   body=ASIGNACION, lista=True, codigos=(201, 400, 404, 409)))
    def agregar_repuesto(id):
        return jsonify(service.agregar_repuesto(id, cuerpo())), 201

    @bp.delete("/<int:id>/repuestos/<int:repuesto_id>")
    @swag_from(doc("servicios", "Quitar repuesto de un servicio y devolver stock", path=["id", "repuesto_id"],
                   codigos=(204, 400, 404)))
    def quitar_repuesto(id, repuesto_id):
        service.quitar_repuesto(id, repuesto_id)
        return "", 204

    @bp.get("/<int:id>/costo")
    @swag_from(doc("servicios", "Costo total de un servicio (mano de obra + repuestos)", path=["id"],
                   codigos=(200, 404)))
    def costo(id):
        return jsonify(service.relacionado(id, "costo"))

    return bp
