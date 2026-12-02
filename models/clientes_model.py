from db import db


class ClientesModel:
    def __init__(self):
        self.db = db
        self.base = "SELECT * FROM clientes"

    def listar(self):
        return self.db.consultar(self.base + " ORDER BY id")

    def obtener(self, id):
        filas = self.db.consultar(self.base + " WHERE id = ?", (id,))
        return filas[0] if filas else None

    def crear(self, d):
        id = self.db.ejecutar("INSERT INTO clientes (nombre, telefono, correo, direccion) VALUES (?, ?, ?, ?)", (d["nombre"], d["telefono"], d["correo"], d["direccion"]))
        return self.obtener(id)

    def actualizar(self, id, d):
        self.db.ejecutar("UPDATE clientes SET nombre = ?, telefono = ?, correo = ?, direccion = ? WHERE id = ?", (d["nombre"], d["telefono"], d["correo"], d["direccion"], id))

    def eliminar(self, id):
        self.db.ejecutar("DELETE FROM clientes WHERE id = ?", (id,))
