from repositories.base_repository import BaseRepository


class ClienteRepository(BaseRepository):
    table = "clientes"
    columns = ("nombre", "cedula", "telefono", "email")

    def motos(self, id):
        return self.consultar("SELECT * FROM motocicletas WHERE cliente_id = %s", (id,))

    def servicios(self, id):
        return self.consultar(
            """SELECT s.id, s.fecha, s.descripcion, s.estado, s.costo_mano_obra,
                      m.placa, me.nombre AS mecanico
               FROM servicios s
               JOIN motocicletas m ON m.id = s.moto_id
               JOIN mecanicos me ON me.id = s.mecanico_id
               WHERE m.cliente_id = %s ORDER BY s.fecha DESC""",
            (id,),
        )
