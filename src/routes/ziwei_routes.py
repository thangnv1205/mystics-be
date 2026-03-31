from flask import Blueprint
ziwei_bp = Blueprint('ziwei', __name__)

@ziwei_bp.route('/', methods=['GET'])
def ping():
    return {'status': 'ok'}
