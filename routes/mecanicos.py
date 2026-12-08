from flask import Blueprint, request
from controllers.mecanicos_ctrl import MecanicosCtrl

bp = Blueprint("mecanicos", __name__)
ctrl = MecanicosCtrl()


@bp.get("/mecanicos")
def listar():
    return ctrl.listar()


@bp.get("/mecanicos/<int:id>")
def obtener(id):
    return ctrl.obtener(id)


@bp.post("/mecanicos")
def crear():
    return ctrl.crear(request.get_json(silent=True))


@bp.put("/mecanicos/<int:id>")
def actualizar(id):
    return ctrl.actualizar(id, request.get_json(silent=True))


@bp.delete("/mecanicos/<int:id>")
def eliminar(id):
    return ctrl.eliminar(id)
