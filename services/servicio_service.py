from errors import exigir
from services.base_service import BaseService

ESTADOS = ("PENDIENTE", "EN_PROCESO", "FINALIZADO")


class ServicioService(BaseService):
    def __init__(self, repo, moto_repo, mecanico_repo, repuesto_repo):
        super().__init__(repo)
        self.moto_repo = moto_repo
        self.mecanico_repo = mecanico_repo
        self.repuesto_repo = repuesto_repo

    def validar(self, datos):
        super().validar(datos)
        mecanico = self.mecanico_repo.obtener(datos["mecanico_id"])
        exigir(datos["estado"] in ESTADOS, f"Estado inválido. Use: {', '.join(ESTADOS)}")
        exigir(datos["estado"] != "FINALIZADO" or datos["costo_mano_obra"] > 0,
               "Para finalizar el servicio el costo de mano de obra debe ser mayor a 0")
        exigir(self.moto_repo.obtener(datos["moto_id"]), "La motocicleta no existe")
        exigir(mecanico and mecanico["activo"], "El mecánico no existe o está inactivo")

    def modificable(self, id):
        exigir(self.obtener(id)["estado"] != "FINALIZADO", "Un servicio finalizado no se puede modificar")

    def actualizar(self, id, datos):
        self.modificable(id)
        return super().actualizar(id, datos)

    def eliminar(self, id):
        self.modificable(id)
        self.repo.eliminar(id)

    def pendientes(self):
        return self.repo.pendientes()

    def por_periodo(self, desde, hasta):
        exigir(desde <= hasta, "La fecha inicial no puede ser mayor a la final")
        return self.repo.por_periodo(desde, hasta)

    def agregar_repuesto(self, id, datos):
        self.modificable(id)
        exigir({"repuesto_id", "cantidad"} <= set(datos), "Se requieren repuesto_id y cantidad")
        repuesto = self.repuesto_repo.obtener(datos["repuesto_id"])
        exigir(repuesto, "El repuesto no existe")
        exigir(datos["cantidad"] > 0, "La cantidad debe ser mayor a 0")
        exigir(repuesto["stock"] >= datos["cantidad"], "Stock insuficiente")
        self.repo.asignar_repuesto(id, datos["repuesto_id"], datos["cantidad"])
        return self.repo.repuestos(id)

    def quitar_repuesto(self, id, repuesto_id):
        self.modificable(id)
        exigir(self.repo.quitar_repuesto(id, repuesto_id), "El repuesto no está asociado al servicio")
