
import os
from flask import Flask, jsonify

app = Flask(__name__)

DOCUMENTOS = [
    {
        "id": "DOC-001",
        "nombre": "Manual de procedimientos administrativos",
        "categoria": "Procedimientos",
        "version": "1.0",
        "estado": "Vigente"
    },
    {
        "id": "DOC-002",
        "nombre": "Protocolo de atención de usuarios",
        "categoria": "Protocolos",
        "version": "2.0",
        "estado": "Vigente"
    },
    {
        "id": "DOC-003",
        "nombre": "Circular de gestión documental",
        "categoria": "Circulares",
        "version": "1.2",
        "estado": "Vigente"
    },
    {
        "id": "DOC-004",
        "nombre": "Manual de gestión interna",
        "categoria": "Procedimientos",
        "version": "1.1",
        "estado": "Vigente"
    },
    {
        "id": "DOC-005",
        "nombre": "Protocolo de recepción de solicitudes",
        "categoria": "Protocolos",
        "version": "1.0",
        "estado": "Vigente"
    },
    {
        "id": "DOC-006",
        "nombre": "Circular de comunicaciones internas",
        "categoria": "Circulares",
        "version": "1.0",
        "estado": "Vigente"
    }
]

@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify(DOCUMENTOS), 200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "servicio": "api",
        "entorno": os.getenv("APP_ENV", "development")
    }), 200

# Validacion del pipeline mediante Pull Request
