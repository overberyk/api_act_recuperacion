from errors import exigir
from services.base_service import BaseService


class MotoService(BaseService):
    def __init__(self, repo, cliente_repo):
        super().__init__(repo)
        self.cliente_repo = cliente_repo

    def validar(self, datos):
        super().validar(datos)
        exigir(self.cliente_repo.obtener(datos["cliente_id"]), "El cliente no existe")

    def con_pendientes(self):
        return self.repo.con_pendientes()
