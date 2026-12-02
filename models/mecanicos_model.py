from db import db


class MecanicosModel:
    def __init__(self):
        self.db = db
        self.base = "SELECT * FROM mecanicos"

    def listar(self):
        return self.db.consultar(self.base + " ORDER BY id")

    def obtener(self, id):
        filas = self.db.consultar(self.base + " WHERE id = ?", (id,))
        return filas[0] if filas else None

    def crear(self, d):
        id = self.db.ejecutar("INSERT INTO mecanicos (nombre, telefono, especialidad) VALUES (?, ?, ?)", (d["nombre"], d["telefono"], d["especialidad"]))
        return self.obtener(id)

    def actualizar(self, id, d):
        self.db.ejecutar("UPDATE mecanicos SET nombre = ?, telefono = ?, especialidad = ? WHERE id = ?", (d["nombre"], d["telefono"], d["especialidad"], id))

    def eliminar(self, id):
        self.db.ejecutar("DELETE FROM mecanicos WHERE id = ?", (id,))
