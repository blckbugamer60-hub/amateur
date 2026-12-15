import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
ARCHIVO_DATOS = "datos.json"


def leer_datos():
    if not os.path.exists(ARCHIVO_DATOS):
        return []
    with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
        contenido = f.read().strip()
        if not contenido:
            return []
        return json.loads(contenido)


@app.route("/users", methods=["GET"])
def ver_usuarios():
    return jsonify(leer_datos()), 200


@app.route("/users", methods=["POST"])
def crear_usuario():
    nuevo = request.get_json(silent=True)
    if not nuevo:
        return jsonify({"error": "no llegaron datos JSON"}), 400

    lista = leer_datos()
    lista.append(nuevo)

    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=2, ensure_ascii=False)

    return jsonify({"estado": "guardado", "total": len(lista)}), 201


if __name__ == "__main__":
    app.run(debug=True)