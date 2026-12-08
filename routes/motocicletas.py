from flask import Blueprint, request
from controllers.motocicletas_ctrl import MotocicletasCtrl

bp = Blueprint("motocicletas", __name__)
ctrl = MotocicletasCtrl()


@bp.get("/motocicletas")
def listar():
    return ctrl.listar()


@bp.get("/motocicletas/<int:id>")
def obtener(id):
    return ctrl.obtener(id)


@bp.post("/motocicletas")
def crear():
    return ctrl.crear(request.get_json(silent=True))


@bp.put("/motocicletas/<int:id>")
def actualizar(id):
    return ctrl.actualizar(id, request.get_json(silent=True))


@bp.delete("/motocicletas/<int:id>")
def eliminar(id):
    return ctrl.eliminar(id)
