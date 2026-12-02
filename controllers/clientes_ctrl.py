import sqlite3
from models.clientes_model import ClientesModel


class ClientesCtrl:
    def __init__(self):
        self.model = ClientesModel()
        self.campos = ["nombre", "telefono", "correo", "direccion"]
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
        return {"ok": True, "mensaje": "Lista de clientes", "data": self.model.listar()}, 200

    def obtener(self, id):
        fila = self.model.obtener(id)
        if not fila:
            return {"ok": False, "mensaje": "Cliente no encontrado"}, 404
        return {"ok": True, "mensaje": "Cliente encontrado", "data": fila}, 200

    def crear(self, d):
        error = self.validar(d)
        if error:
            return {"ok": False, "mensaje": error}, 400
        try:
            nuevo = self.model.crear(d)
        except sqlite3.IntegrityError:
            return {"ok": False, "mensaje": "Correo duplicado"}, 409
        return {"ok": True, "mensaje": "Cliente creado", "data": nuevo}, 201

    def actualizar(self, id, d):
        if not self.model.obtener(id):
            return {"ok": False, "mensaje": "Cliente no encontrado"}, 404
        error = self.validar(d)
        if error:
            return {"ok": False, "mensaje": error}, 400
        try:
            self.model.actualizar(id, d)
        except sqlite3.IntegrityError:
            return {"ok": False, "mensaje": "Correo duplicado"}, 409
        return {"ok": True, "mensaje": "Cliente actualizado", "data": self.model.obtener(id)}, 200

    def eliminar(self, id):
        if not self.model.obtener(id):
            return {"ok": False, "mensaje": "Cliente no encontrado"}, 404
        try:
            self.model.eliminar(id)
        except sqlite3.IntegrityError:
            return {"ok": False, "mensaje": "No se puede eliminar: el cliente tiene motocicletas asociadas"}, 409
        return {"ok": True, "mensaje": "Cliente eliminado", "data": None}, 200
