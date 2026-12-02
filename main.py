from flask import Flask, jsonify
from flask_cors import CORS
from routes.clientes import bp as clientes_bp
from routes.motocicletas import bp as motocicletas_bp
from routes.mecanicos import bp as mecanicos_bp
from routes.servicios import bp as servicios_bp
from routes.repuestos import bp as repuestos_bp

app = Flask(__name__)
CORS(app)

for bp in [clientes_bp, motocicletas_bp, mecanicos_bp, servicios_bp, repuestos_bp]:
    app.register_blueprint(bp)


@app.errorhandler(404)
def no_encontrado(e):
    return jsonify({"ok": False, "mensaje": "Ruta no encontrada"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
