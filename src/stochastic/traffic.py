import random

def get_traffic_multiplier(hour, weather="clear"):
    """
    Requirement 3: Stochastic Traffic Model
    Calculates delay based on peak hours and weather conditions.
    """
    # Peak hours: 8-10 AM, 5-8 PM (17:00-20:00)
    is_peak = (8 <= hour <= 10) or (17 <= hour <= 20)
    jam_prob = 0.65 if is_peak else 0.20
    
    # Weather impact
    if weather == "rain": jam_prob *= 1.3
    if weather == "storm": jam_prob *= 2.1
    
    # Stochastic Jam calculation
    if random.random() < jam_prob:
        return random.uniform(1.5, 3.0)  # Delay multiplier
    return 1.0  # Normal flow