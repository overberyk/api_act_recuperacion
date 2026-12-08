from db import db


class MotocicletasModel:
    def __init__(self):
        self.db = db
        self.base = "SELECT m.*, c.nombre AS cliente_nombre FROM motocicletas m JOIN clientes c ON c.id = m.cliente_id"

    def listar(self):
        return self.db.consultar(self.base + " ORDER BY m.id")

    def obtener(self, id):
        filas = self.db.consultar(self.base + " WHERE m.id = ?", (id,))
        return filas[0] if filas else None

    def crear(self, d):
        id = self.db.ejecutar("INSERT INTO motocicletas (placa, marca, modelo, anio, cliente_id) VALUES (?, ?, ?, ?, ?)", (d["placa"], d["marca"], d["modelo"], d["anio"], d["cliente_id"]))
        return self.obtener(id)

    def actualizar(self, id, d):
        self.db.ejecutar("UPDATE motocicletas SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ? WHERE id = ?", (d["placa"], d["marca"], d["modelo"], d["anio"], d["cliente_id"], id))

    def eliminar(self, id):
        self.db.ejecutar("DELETE FROM motocicletas WHERE id = ?", (id,))
