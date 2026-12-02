from flask import Blueprint, request
from controllers.clientes_ctrl import ClientesCtrl

bp = Blueprint("clientes", __name__)
ctrl = ClientesCtrl()


@bp.get("/clientes")
def listar():
    return ctrl.listar()


@bp.get("/clientes/<int:id>")
def obtener(id):
    return ctrl.obtener(id)


@bp.post("/clientes")
def crear():
    return ctrl.crear(request.get_json(silent=True))


@bp.put("/clientes/<int:id>")
def actualizar(id):
    return ctrl.actualizar(id, request.get_json(silent=True))


@bp.delete("/clientes/<int:id>")
def eliminar(id):
    return ctrl.eliminar(id)
