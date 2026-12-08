from flask import Blueprint, request
from controllers.repuestos_ctrl import RepuestosCtrl

bp = Blueprint("repuestos", __name__)
ctrl = RepuestosCtrl()


@bp.get("/repuestos")
def listar():
    return ctrl.listar()


@bp.get("/repuestos/<int:id>")
def obtener(id):
    return ctrl.obtener(id)


@bp.post("/repuestos")
def crear():
    return ctrl.crear(request.get_json(silent=True))


@bp.put("/repuestos/<int:id>")
def actualizar(id):
    return ctrl.actualizar(id, request.get_json(silent=True))


@bp.delete("/repuestos/<int:id>")
def eliminar(id):
    return ctrl.eliminar(id)
