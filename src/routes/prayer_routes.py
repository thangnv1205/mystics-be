from flask import Blueprint
prayer_bp = Blueprint('prayer', __name__)

@prayer_bp.route('/list', methods=['GET'])
def list_prayers():
    return {'status': 'ok', 'message': 'Prayer list endpoint'}
