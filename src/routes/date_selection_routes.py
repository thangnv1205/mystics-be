from flask import Blueprint
date_selection_bp = Blueprint('date_selection', __name__)

@date_selection_bp.route('/', methods=['GET'])
def ping():
    return {'status': 'ok'}
