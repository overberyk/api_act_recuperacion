from database import db_cursor
from repositories.base_repository import BaseRepository

DEVOLVER_STOCK = """UPDATE repuestos r JOIN servicio_repuestos sr ON sr.repuesto_id = r.id
                    SET r.stock = r.stock + sr.cantidad WHERE sr.servicio_id = %s"""


class ServicioRepository(BaseRepository):
    table = "servicios"
    columns = ("descripcion", "fecha", "estado", "costo_mano_obra", "moto_id", "mecanico_id")

    def eliminar(self, id):
        with db_cursor() as cur:
            cur.execute(DEVOLVER_STOCK, (id,))
            cur.execute("DELETE FROM servicios WHERE id = %s", (id,))

    def asignar_repuesto(self, id, repuesto_id, cantidad):
        with db_cursor() as cur:
            cur.execute("UPDATE repuestos SET stock = stock - %s WHERE id = %s", (cantidad, repuesto_id))
            cur.execute(
                """INSERT INTO servicio_repuestos (servicio_id, repuesto_id, cantidad) VALUES (%s, %s, %s)
                   ON DUPLICATE KEY UPDATE cantidad = cantidad + VALUES(cantidad)""",
                (id, repuesto_id, cantidad),
            )

    def quitar_repuesto(self, id, repuesto_id):
        with db_cursor() as cur:
            cur.execute(DEVOLVER_STOCK + " AND sr.repuesto_id = %s", (id, repuesto_id))
            cur.execute(
                "DELETE FROM servicio_repuestos WHERE servicio_id = %s AND repuesto_id = %s",
                (id, repuesto_id),
            )
            return cur.rowcount

    def pendientes(self):
        return self.consultar(
            """SELECT s.id, s.fecha, s.descripcion, s.estado, m.placa,
                      c.nombre AS cliente, me.nombre AS mecanico
               FROM servicios s
               JOIN motocicletas m ON m.id = s.moto_id
               JOIN clientes c ON c.id = m.cliente_id
               JOIN mecanicos me ON me.id = s.mecanico_id
               WHERE s.estado <> 'FINALIZADO' ORDER BY s.fecha"""
        )

    def por_periodo(self, desde, hasta):
        return self.consultar(
            """SELECT s.*, m.placa FROM servicios s
               JOIN motocicletas m ON m.id = s.moto_id
               WHERE s.fecha BETWEEN %s AND %s ORDER BY s.fecha""",
            (desde, hasta),
        )

    def repuestos(self, id):
        return self.consultar(
            """SELECT r.id, r.nombre, r.precio, sr.cantidad, r.precio * sr.cantidad AS subtotal
               FROM servicio_repuestos sr JOIN repuestos r ON r.id = sr.repuesto_id
               WHERE sr.servicio_id = %s""",
            (id,),
        )

    def costo(self, id):
        return self.consultar(
            """SELECT s.id AS servicio_id, s.costo_mano_obra,
                      COALESCE(SUM(r.precio * sr.cantidad), 0) AS costo_repuestos,
                      s.costo_mano_obra + COALESCE(SUM(r.precio * sr.cantidad), 0) AS total
               FROM servicios s
               LEFT JOIN servicio_repuestos sr ON sr.servicio_id = s.id
               LEFT JOIN repuestos r ON r.id = sr.repuesto_id
               WHERE s.id = %s GROUP BY s.id, s.costo_mano_obra""",
            (id,),
        )[0]
