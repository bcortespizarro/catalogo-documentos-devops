
from flask import Flask, jsonify

app = Flask(__name__)

# Catalogo simulado de documentos administrativos
documentos = [
    {
        "id": 1,
        "nombre": "Reglamento Interno",
        "categoria": "Normativa",
        "descripcion": "Documento con las normas y procedimientos internos."
    },
    {
        "id": 2,
        "nombre": "Manual de Procedimientos",
        "categoria": "Administracion",
        "descripcion": "Describe los procedimientos administrativos."
    },
    {
        "id": 3,
        "nombre": "Registro de Solicitudes",
        "categoria": "Registros",
        "descripcion": "Listado de solicitudes recibidas por la unidad."
    },
    {
        "id": 4,
        "nombre": "Informe de Gestion",
        "categoria": "Informes",
        "descripcion": "Resumen de las actividades realizadas."
    }
]

# Endpoint para comprobar el estado del servicio
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "estado": "funcionando",
        "servicio": "API de documentos"
    }), 200

# Endpoint para entregar el catalogo de documentos
@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify(documentos), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
