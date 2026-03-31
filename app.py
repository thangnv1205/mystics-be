import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv

# Import removed

load_dotenv()

app = Flask(__name__)
CORS(app)

from src.routes.astrology_routes import astrology_bp
from src.routes.consultant_routes import consultant_bp
from src.routes.oracle_routes import oracle_bp
from src.routes.almanac_routes import almanac_bp
from src.routes.prayer_routes import prayer_bp
from src.routes.genealogy_routes import genealogy_bp
from src.routes.feng_shui_routes import feng_shui_bp
from src.routes.ziwei_routes import ziwei_bp
from src.routes.date_selection_routes import date_selection_bp
from src.routes.onomastics_routes import onomastics_bp
from src.routes.physiognomy_routes import physiognomy_bp
from src.routes.biorhythm_routes import biorhythm_bp


app.register_blueprint(astrology_bp, url_prefix='/api/astrology')
app.register_blueprint(consultant_bp, url_prefix='/api')
app.register_blueprint(oracle_bp, url_prefix='/api/oracle')
app.register_blueprint(almanac_bp, url_prefix='/api/almanac')
app.register_blueprint(prayer_bp, url_prefix='/api/prayers')
app.register_blueprint(genealogy_bp, url_prefix='/api/genealogy')
app.register_blueprint(feng_shui_bp, url_prefix='/api/feng-shui')
app.register_blueprint(ziwei_bp, url_prefix='/api/ziwei')
app.register_blueprint(date_selection_bp, url_prefix='/api/date-selection')
app.register_blueprint(onomastics_bp, url_prefix='/api/onomastics')
app.register_blueprint(physiognomy_bp, url_prefix='/api/physiognomy')
app.register_blueprint(biorhythm_bp, url_prefix='/api/biorhythm')


@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Mysticism Backend is running (Modular Base)"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
