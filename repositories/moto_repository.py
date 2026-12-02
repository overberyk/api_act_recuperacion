from repositories.base_repository import BaseRepository


class MotoRepository(BaseRepository):
    table = "motocicletas"
    columns = ("placa", "marca", "modelo", "anio", "cliente_id")

    def servicios(self, id):
        return self.consultar(
            """SELECT s.id, s.fecha, s.descripcion, s.estado, s.costo_mano_obra, me.nombre AS mecanico
               FROM servicios s JOIN mecanicos me ON me.id = s.mecanico_id
               WHERE s.moto_id = %s ORDER BY s.fecha DESC""",
            (id,),
        )

    def con_pendientes(self):
        return self.consultar(
            """SELECT DISTINCT m.*, c.nombre AS cliente
               FROM motocicletas m
               JOIN clientes c ON c.id = m.cliente_id
               JOIN servicios s ON s.moto_id = m.id
               WHERE s.estado <> 'FINALIZADO'"""
        )
