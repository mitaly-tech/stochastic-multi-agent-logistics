def process_returns(orders: List[Dict]) -> List[Dict]:
    """
    Identifies 5% unpredictable returns and converts them into 
    pickup nodes for the solver to minimize 'empty miles'.
    """
    for order in orders:
        if np.random.random() < 0.05:
            order['is_return'] = True
            order['demand'] *= -1  # Negative demand signifies a pickup
    return orders

def get_haversine_distance(coord1, coord2):
    """Calculate geographic distance for real-world coordinate mapping."""
    # Implementation of Haversine formula
    pass