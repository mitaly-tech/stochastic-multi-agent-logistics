def calculate_spoilage_penalty(delivery_time_mins):
    """
    Linear decay after 4 hours (240 mins), total loss at 6 hours (360 mins).
    Penalty: $50 (spoiled) + $200 (compensation) = $250 total.
    """
    if delivery_time_mins <= 240:
        return 0
    if delivery_time_mins >= 360:
        return 250
    
    # Linear decay between 4 and 6 hours
    fraction_late = (delivery_time_mins - 240) / (360 - 240)
    return fraction_late * 250