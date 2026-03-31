from flask import Blueprint
physiognomy_bp = Blueprint('physiognomy', __name__)

@physiognomy_bp.route('/', methods=['GET'])
def ping():
    return {'status': 'ok'}
