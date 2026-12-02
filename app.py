from datetime import date
from decimal import Decimal

import mysql.connector
from flasgger import Swagger
from flask import Flask, jsonify
from flask.json.provider import DefaultJSONProvider
from werkzeug.exceptions import HTTPException

from errors import NoEncontradoError, ReglaNegocioError
from repositories.cliente_repository import ClienteRepository
from repositories.mecanico_repository import MecanicoRepository
from repositories.moto_repository import MotoRepository
from repositories.repuesto_repository import RepuestoRepository
from repositories.servicio_repository import ServicioRepository
from routes import cliente_routes, mecanico_routes, moto_routes, repuesto_routes, servicio_routes
from services.cliente_service import ClienteService
from services.mecanico_service import MecanicoService
from services.moto_service import MotoService
from services.repuesto_service import RepuestoService
from services.servicio_service import ServicioService

ERRORES = {
    NoEncontradoError: 404,
    ReglaNegocioError: 400,
    mysql.connector.IntegrityError: 409,
    mysql.connector.DatabaseError: 400,
}


class JsonProvider(DefaultJSONProvider):
    ensure_ascii = False

    def default(self, o):
        convertidos = {Decimal: float, date: str}
        return convertidos.get(type(o), super().default)(o)


def crear_app():
    app = Flask(__name__)
    app.json = JsonProvider(app)
    app.config["SWAGGER"] = {"title": "API Taller de Motocicletas", "uiversion": 3}
    Swagger(app)

    clientes, motos = ClienteRepository(), MotoRepository()
    mecanicos, servicios, repuestos = MecanicoRepository(), ServicioRepository(), RepuestoRepository()

    app.register_blueprint(cliente_routes.crear(ClienteService(clientes)))
    app.register_blueprint(moto_routes.crear(MotoService(motos, clientes)))
    app.register_blueprint(mecanico_routes.crear(MecanicoService(mecanicos)))
    app.register_blueprint(servicio_routes.crear(ServicioService(servicios, motos, mecanicos, repuestos)))
    app.register_blueprint(repuesto_routes.crear(RepuestoService(repuestos)))

    for tipo, codigo in ERRORES.items():
        app.register_error_handler(tipo, lambda e, c=codigo: (jsonify(error=str(e)), c))
    app.register_error_handler(HTTPException, lambda e: (jsonify(error=e.description), e.code))
    return app


if __name__ == "__main__":
    crear_app().run(debug=True)
