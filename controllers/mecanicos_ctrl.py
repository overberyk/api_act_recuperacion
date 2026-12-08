import sqlite3
from models.mecanicos_model import MecanicosModel


class MecanicosCtrl:
    def __init__(self):
        self.model = MecanicosModel()
        self.campos = ["nombre", "telefono", "especialidad"]
        self.tipos = {}

    def validar(self, d):
        if not isinstance(d, dict):
            return "Se requiere un JSON valido"
        for c in self.campos:
            if str(d.get(c, "")).strip() == "":
                return c + " es requerido"
        for campo, tipo in self.tipos.items():
            try:
                d[campo] = tipo(d[campo])
            except (ValueError, TypeError):
                return campo + " tiene un valor invalido"
        return None

    def listar(self):
        return {"ok": True, "mensaje": "Lista de mecanicos", "data": self.model.listar()}, 200

    def obtener(self, id):
        fila = self.model.obtener(id)
        if not fila:
            return {"ok": False, "mensaje": "Mecanico no encontrado"}, 404
        return {"ok": True, "mensaje": "Mecanico encontrado", "data": fila}, 200

    def crear(self, d):
        error = self.validar(d)
        if error:
            return {"ok": False, "mensaje": error}, 400
        try:
            nuevo = self.model.crear(d)
        except sqlite3.IntegrityError:
            return {"ok": False, "mensaje": "Datos duplicados o invalidos"}, 409
        return {"ok": True, "mensaje": "Mecanico creado", "data": nuevo}, 201

    def actualizar(self, id, d):
        if not self.model.obtener(id):
            return {"ok": False, "mensaje": "Mecanico no encontrado"}, 404
        error = self.validar(d)
        if error:
            return {"ok": False, "mensaje": error}, 400
        try:
            self.model.actualizar(id, d)
        except sqlite3.IntegrityError:
            return {"ok": False, "mensaje": "Datos duplicados o invalidos"}, 409
        return {"ok": True, "mensaje": "Mecanico actualizado", "data": self.model.obtener(id)}, 200

    def eliminar(self, id):
        if not self.model.obtener(id):
            return {"ok": False, "mensaje": "Mecanico no encontrado"}, 404
        self.model.eliminar(id)
        return {"ok": True, "mensaje": "Mecanico eliminado", "data": None}, 200
