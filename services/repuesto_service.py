from errors import exigir
from services.base_service import BaseService


class RepuestoService(BaseService):
    def validar(self, datos):
        super().validar(datos)
        exigir(datos["precio"] > 0, "El precio debe ser mayor a 0")
        exigir(datos["stock"] >= 0, "El stock no puede ser negativo")

    def bajo_stock(self, limite):
        return self.repo.bajo_stock(limite)
