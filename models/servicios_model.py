from db import db


class ServiciosModel:
    def __init__(self):
        self.db = db
        self.base = "SELECT * FROM servicios"

    def listar(self):
        return self.db.consultar(self.base + " ORDER BY id")

    def obtener(self, id):
        filas = self.db.consultar(self.base + " WHERE id = ?", (id,))
        return filas[0] if filas else None

    def crear(self, d):
        id = self.db.ejecutar("INSERT INTO servicios (nombre, descripcion, precio) VALUES (?, ?, ?)", (d["nombre"], d["descripcion"], d["precio"]))
        return self.obtener(id)

    def actualizar(self, id, d):
        self.db.ejecutar("UPDATE servicios SET nombre = ?, descripcion = ?, precio = ? WHERE id = ?", (d["nombre"], d["descripcion"], d["precio"], id))

    def eliminar(self, id):
        self.db.ejecutar("DELETE FROM servicios WHERE id = ?", (id,))
