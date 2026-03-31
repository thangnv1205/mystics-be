from flask import Blueprint, request, jsonify
from datetime import datetime
from src.biorhythm.cycles import BiorhythmCalculator

biorhythm_bp = Blueprint('biorhythm', __name__)

@biorhythm_bp.route('/', methods=['GET'])
def ping():
    return jsonify({'status': 'ok'})

@biorhythm_bp.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        dob_str = data.get('dob') # e.g. "1995-05-15"
        target_str = data.get('target_date') # e.g. "2024-03-31" or none
        
        if not dob_str:
            return jsonify({"status": "error", "message": "Missing 'dob' mapping (YYYY-MM-DD)"}), 400
            
        dob = datetime.strptime(dob_str, '%Y-%m-%d')
        
        if target_str:
            target_date = datetime.strptime(target_str, '%Y-%m-%d')
        else:
            target_date = datetime.now()
            
        chart_data = BiorhythmCalculator.calculate_chart_data(dob, target_date, days_before=15, days_after=15)
        today_data = BiorhythmCalculator.calculate_single_day(dob, target_date)
        
        return jsonify({
            "status": "success",
            "data": {
                "target_date": target_date.strftime('%Y-%m-%d'),
                "dob": dob.strftime('%Y-%m-%d'),
                "today_values": today_data,
                "chart": chart_data
            }
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
