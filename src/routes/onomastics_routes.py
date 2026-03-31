from flask import Blueprint
onomastics_bp = Blueprint('onomastics', __name__)

@onomastics_bp.route('/', methods=['GET'])
def ping():
    return {'status': 'ok'}
