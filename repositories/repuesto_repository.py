from repositories.base_repository import BaseRepository


class RepuestoRepository(BaseRepository):
    table = "repuestos"
    columns = ("nombre", "precio", "stock")

    def servicios(self, id):
        return self.consultar(
            """SELECT s.id, s.fecha, s.descripcion, s.estado, sr.cantidad, m.placa
               FROM servicio_repuestos sr
               JOIN servicios s ON s.id = sr.servicio_id
               JOIN motocicletas m ON m.id = s.moto_id
               WHERE sr.repuesto_id = %s ORDER BY s.fecha DESC""",
            (id,),
        )

    def bajo_stock(self, limite):
        return self.consultar("SELECT * FROM repuestos WHERE stock <= %s ORDER BY stock", (limite,))
