from flask import Blueprint, jsonify, request
from src.astrology.four_pillars.calculator import FourPillarsCalculator

astrology_bp = Blueprint('astrology', __name__)

@astrology_bp.route('/analyze', methods=['POST'])
def analyze_bazi():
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
            
        result = FourPillarsCalculator.calculate(year, month, day, hour, minute, is_solar, gender)
        
        return jsonify({
            "status": "success",
            "data": result
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
