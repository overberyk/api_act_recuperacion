from db import db


class RepuestosModel:
    def __init__(self):
        self.db = db
        self.base = "SELECT * FROM repuestos"

    def listar(self):
        return self.db.consultar(self.base + " ORDER BY id")

    def obtener(self, id):
        filas = self.db.consultar(self.base + " WHERE id = ?", (id,))
        return filas[0] if filas else None

    def crear(self, d):
        id = self.db.ejecutar("INSERT INTO repuestos (nombre, stock, precio) VALUES (?, ?, ?)", (d["nombre"], d["stock"], d["precio"]))
        return self.obtener(id)

    def actualizar(self, id, d):
        self.db.ejecutar("UPDATE repuestos SET nombre = ?, stock = ?, precio = ? WHERE id = ?", (d["nombre"], d["stock"], d["precio"], id))

    def eliminar(self, id):
        self.db.ejecutar("DELETE FROM repuestos WHERE id = ?", (id,))
