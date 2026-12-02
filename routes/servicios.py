from flask import Blueprint, request
from controllers.servicios_ctrl import ServiciosCtrl

bp = Blueprint("servicios", __name__)
ctrl = ServiciosCtrl()


@bp.get("/servicios")
def listar():
    return ctrl.listar()


@bp.get("/servicios/<int:id>")
def obtener(id):
    return ctrl.obtener(id)


@bp.post("/servicios")
def crear():
    return ctrl.crear(request.get_json(silent=True))


@bp.put("/servicios/<int:id>")
def actualizar(id):
    return ctrl.actualizar(id, request.get_json(silent=True))


@bp.delete("/servicios/<int:id>")
def eliminar(id):
    return ctrl.eliminar(id)
