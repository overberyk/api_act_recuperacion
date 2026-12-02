from database import db_cursor


class BaseRepository:
    table = ""
    columns = ()

    def consultar(self, sql, params=()):
        with db_cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall()

    def listar(self):
        return self.consultar(f"SELECT * FROM {self.table}")

    def obtener(self, id):
        filas = self.consultar(f"SELECT * FROM {self.table} WHERE id = %s", (id,))
        return next(iter(filas), None)

    def crear(self, datos):
        campos = ", ".join(self.columns)
        marcas = ", ".join(["%s"] * len(self.columns))
        with db_cursor() as cur:
            cur.execute(f"INSERT INTO {self.table} ({campos}) VALUES ({marcas})", self.valores(datos))
            return cur.lastrowid

    def actualizar(self, id, datos):
        asignaciones = ", ".join(f"{c} = %s" for c in self.columns)
        with db_cursor() as cur:
            cur.execute(f"UPDATE {self.table} SET {asignaciones} WHERE id = %s", self.valores(datos) + [id])

    def eliminar(self, id):
        with db_cursor() as cur:
            cur.execute(f"DELETE FROM {self.table} WHERE id = %s", (id,))

    def valores(self, datos):
        return [datos[c] for c in self.columns]
