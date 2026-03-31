from flask import Blueprint
feng_shui_bp = Blueprint('feng_shui', __name__)

@feng_shui_bp.route('/', methods=['GET'])
def ping():
    return {'status': 'ok'}
