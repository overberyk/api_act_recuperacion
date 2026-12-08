import os
import sqlite3


class Db:
    def __init__(self):
        base = os.path.dirname(os.path.abspath(__file__))
        self.ruta = os.path.join(base, "taller.db")
        self.script = os.path.join(base, "database.sql")
        if not os.path.exists(self.ruta):
            con = self.conectar()
            with open(self.script, encoding="utf-8") as f:
                con.executescript(f.read())
            con.close()

    def conectar(self):
        con = sqlite3.connect(self.ruta)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def consultar(self, sql, params=()):
        con = self.conectar()
        filas = con.execute(sql, params).fetchall()
        con.close()
        return [dict(f) for f in filas]

    def ejecutar(self, sql, params=()):
        con = self.conectar()
        try:
            cur = con.execute(sql, params)
            con.commit()
            return cur.lastrowid
        finally:
            con.close()


db = Db()
