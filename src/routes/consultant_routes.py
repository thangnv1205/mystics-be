from flask import Blueprint, jsonify, request
from src.astrology.four_pillars.calculator import FourPillarsCalculator
from src.services.openrouter_service import AstrologyConsultantService

consultant_bp = Blueprint('consultant', __name__)

@consultant_bp.route('/interpret', methods=['POST'])
def interpret_bazi():
    try:
        data = request.json
        year = data.get('year')
        month = data.get('month')
        day = data.get('day')
        hour = data.get('hour', 12)
        minute = data.get('minute', 0)
        is_solar = data.get('is_solar', True)
        gender = data.get('gender', 1)

        if not all([year, month, day]):
            return jsonify({"status": "error", "message": "Missing date parameters"}), 400
            
        four_pillars_data = FourPillarsCalculator.calculate(year, month, day, hour, minute, is_solar, gender)
        
        interpretation = AstrologyConsultantService.get_interpretation(four_pillars_data)
        
        return jsonify({
            "status": "success",
            "interpretation": interpretation
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
