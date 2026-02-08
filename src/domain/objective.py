"""
Requirement A: Multi-Objective Optimization Function
This module defines the weighted loss function that balances operational costs,
customer satisfaction (via perishability penalties), and risk mitigation.
"""

def calculate_breakdown_risk(distance_km, vehicle_type):
    """
    Requirement 5: Risk Mitigation Logic
    Vehicle breakdown: 2% chance per trip (exponential distribution).
    Longer distances increase the cumulative probability of failure.
    """
    # Simple risk modeling: risk increases with distance
    # Breakdown rates: Heavy Trucks (high), Vans (medium), Bikes (low)
    risk_factors = {
        'heavy': 0.05, 
        'medium': 0.03, 
        'bike': 0.01
    }
    factor = risk_factors.get(vehicle_type, 0.02)
    return distance_km * factor

def total_cost_function(distance, fuel_cost, perish_penalty, breakdown_risk):
    """
    Weighted Loss Function Formulation:
    J = (w1 * FuelCost) + (w2 * QualityPenalty) + (w3 * RiskScore)
    """
    
    # WEIGHT JUSTIFICATION (For your report):
    # w1 (Operational): Baseline cost of doing business.
    # w2 (Satisfaction): Weighted highest (1.2) because spoiled goods 
    #    lead to massive customer churn and high compensation costs ($250).
    # w3 (Risk): Weighted at 0.8 to prevent sending old/unreliable vehicles 
    #    on extremely long, critical routes.
    
    w1 = 1.0  # Operational Cost Weight
    w2 = 1.2  # Customer Satisfaction / Freshness Weight
    w3 = 0.8  # Risk Mitigation Weight

    # The mathematical engine
    operational_component = distance * fuel_cost
    satisfaction_component = perish_penalty
    risk_component = breakdown_risk

    total_score = (w1 * operational_component) + \
                  (w2 * satisfaction_component) + \
                  (w3 * risk_component)
                  
    return total_score