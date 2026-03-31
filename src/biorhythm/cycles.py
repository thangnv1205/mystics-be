import math
from datetime import datetime, timedelta

class BiorhythmCalculator:
    # Standard biorhythm cycles in days
    CYCLES = {
        'physical': 23.0,
        'emotional': 28.0,
        'intellectual': 33.0
    }

    @staticmethod
    def calculate_single_day(dob: datetime, target_date: datetime) -> dict:
        """Calculates biorhythm values for a specific target date."""
        # Calculate days lived
        delta = target_date.date() - dob.date()
        t = delta.days

        return {
            'physical': round(math.sin((2 * math.pi * t) / BiorhythmCalculator.CYCLES['physical']) * 100, 2),
            'emotional': round(math.sin((2 * math.pi * t) / BiorhythmCalculator.CYCLES['emotional']) * 100, 2),
            'intellectual': round(math.sin((2 * math.pi * t) / BiorhythmCalculator.CYCLES['intellectual']) * 100, 2)
        }

    @staticmethod
    def calculate_chart_data(dob: datetime, target_date: datetime, days_before: int = 15, days_after: int = 15) -> list:
        """Calculates a range of biorhythm data for plotting a chart."""
        data = []
        start_date = target_date - timedelta(days=days_before)
        
        for i in range(days_before + days_after + 1):
            current_date = start_date + timedelta(days=i)
            daily_vals = BiorhythmCalculator.calculate_single_day(dob, current_date)
            
            data.append({
                'date': current_date.strftime('%Y-%m-%d'),
                'is_target_date': current_date.date() == target_date.date(),
                'physical': daily_vals['physical'],
                'emotional': daily_vals['emotional'],
                'intellectual': daily_vals['intellectual']
            })
            
        return data
