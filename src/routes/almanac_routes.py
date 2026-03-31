from flask import Blueprint
almanac_bp = Blueprint('almanac', __name__)

@almanac_bp.route('/daily', methods=['GET'])
def get_daily():
    return {'status': 'ok', 'message': 'Almanac daily endpoint'}
