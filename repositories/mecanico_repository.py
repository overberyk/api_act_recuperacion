from repositories.base_repository import BaseRepository


class MecanicoRepository(BaseRepository):
    table = "mecanicos"
    columns = ("nombre", "especialidad", "telefono", "activo")

    def servicios(self, id):
        return self.consultar(
            """SELECT s.id, s.fecha, s.descripcion, s.estado, m.placa, c.nombre AS cliente
               FROM servicios s
               JOIN motocicletas m ON m.id = s.moto_id
               JOIN clientes c ON c.id = m.cliente_id
               WHERE s.mecanico_id = %s ORDER BY s.fecha DESC""",
            (id,),
        )
