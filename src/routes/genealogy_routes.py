from flask import Blueprint
genealogy_bp = Blueprint('genealogy', __name__)

@genealogy_bp.route('/tree', methods=['GET'])
def get_tree():
    return {'status': 'ok', 'message': 'Genealogy tree endpoint'}
