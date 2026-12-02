from errors import NoEncontradoError, exigir


class BaseService:
    def __init__(self, repo):
        self.repo = repo

    def listar(self):
        return self.repo.listar()

    def obtener(self, id):
        registro = self.repo.obtener(id)
        if registro is None:
            raise NoEncontradoError(f"Registro {id} no encontrado en {self.repo.table}")
        return registro

    def validar(self, datos):
        faltantes = [c for c in self.repo.columns if c not in datos]
        exigir(not faltantes, f"Campos requeridos faltantes: {', '.join(faltantes)}")

    def crear(self, datos):
        self.validar(datos)
        return self.obtener(self.repo.crear(datos))

    def actualizar(self, id, datos):
        self.obtener(id)
        self.validar(datos)
        self.repo.actualizar(id, datos)
        return self.obtener(id)

    def eliminar(self, id):
        self.obtener(id)
        self.repo.eliminar(id)

    def relacionado(self, id, consulta):
        self.obtener(id)
        return getattr(self.repo, consulta)(id)
