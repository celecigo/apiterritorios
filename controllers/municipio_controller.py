from flask import Blueprint, request, jsonify
from services.municipio_service import MunicipioService

# Importar la sesión de la base de datos desde config/database.py
from config.database import get_db_session

municipio_bp = Blueprint('municipio_bp', __name__)

# Instancia global de servicio
service = MunicipioService(get_db_session())


@municipio_bp.route('/municipios', methods=['GET'])
def get_municipios():
    municipios = service.listar_municipios()
    return jsonify([{'id': m.id, 'municipio': m.municipio, 'descripcion': m.descripcion, 'departamento_id': m.departamento_id} for m in municipios]), 200


@municipio_bp.route('/municipios/<int:municipio_id>', methods=['GET'])
def get_municipio(municipio_id):
    m = service.obtener_municipio(municipio_id)
    if m:
        return jsonify({'id': m.id, 'municipio': m.municipio, 'descripcion': m.descripcion, 'departamento_id': m.departamento_id}), 200
    return jsonify({'error': 'Municipio no encontrado'}), 404


@municipio_bp.route('/municipios', methods=['POST'])
def create_municipio():
    data = request.get_json()
    municipio = data.get('municipio')
    descripcion = data.get('descripcion')
    departamento_id = data.get('departamento_id')
    if not municipio or not descripcion:
        return jsonify({'error': 'municipio y descripcion son obligatorios'}), 400
    m = service.crear_municipio(municipio, descripcion, departamento_id)
    return jsonify({'id': m.id, 'municipio': m.municipio, 'descripcion': m.descripcion, 'departamento_id': m.departamento_id}), 201


@municipio_bp.route('/municipios/<int:municipio_id>', methods=['PUT'])
def update_municipio(municipio_id):
    data = request.get_json()
    municipio = data.get('municipio')
    descripcion = data.get('descripcion')
    departamento_id = data.get('departamento_id')
    m = service.actualizar_municipio(municipio_id, municipio, descripcion, departamento_id)
    if m:
        return jsonify({'id': m.id, 'municipio': m.municipio, 'descripcion': m.descripcion, 'departamento_id': m.departamento_id}), 200
    return jsonify({'error': 'Municipio no encontrado'}), 404


@municipio_bp.route('/municipios/<int:municipio_id>', methods=['DELETE'])
def delete_municipio(municipio_id):
    m = service.eliminar_municipio(municipio_id)
    if m:
        return jsonify({'message': 'Municipio eliminado'}), 200
    return jsonify({'error': 'Municipio no encontrado'}), 404
