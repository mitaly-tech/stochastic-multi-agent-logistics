import numpy as np
import random
# Import from your existing modular structure
from src.engine.solver import LogisticsEngine
from src.stochastic.traffic import get_traffic_multiplier

def run_3hr_cycle(current_hour, weather_condition="clear"):
    print(f"\n" + "="*60)
    print(f"STOCHASTIC LOGISTICS SYSTEM - CYCLE START: {current_hour}:00")
    print(f"CURRENT WEATHER: {weather_condition.upper()}")
    print(f"="*60)
    
    # 1. REQUIREMENT 6: Volatile Fuel Simulation
    # Normal distribution ±8% variation
    fuel_mod = np.random.normal(1.0, 0.08)
    print(f"[*] Market Fuel Multiplier: {fuel_mod:.2f}")
    
    # 2. REQUIREMENT 3: Stochastic Traffic Impact
    # Calculate how traffic affects travel times for this cycle
    traffic_delay = get_traffic_multiplier(current_hour, weather_condition)
    print(f"[*] Calculated Traffic Delay Multiplier: {traffic_delay:.2f}x")
    
    # 3. Setup 50 Zones (Synthetic Data)
    size = 50 
    # Distance matrix modified by the stochastic traffic delay
    base_dist = np.random.randint(5, 50, size=(size, size))
    real_time_matrix = (base_dist * traffic_delay).astype(int)
    
    # 4. Initialize & Solve
    print("[*] Initializing Multi-Objective Guided Local Search...")
    engine = LogisticsEngine(
        real_time_matrix, 
        num_vehicles=25, 
        fuel_price_mod=fuel_mod
    )
    solution = engine.solve()
    
    # 5. Result Output Logic
    if solution:
        print("\n[SUCCESS] Production-Grade Routing Found")
        print("-" * 30)
        routes = engine.get_routes(solution)
        
        active_count = 0
        for i, route in enumerate(routes):
            if len(route) > 2:
                active_count += 1
                # Format: V01 (Vehicle Type): Stop -> Stop
                print(f"V{i:02}: {' -> '.join(map(str, route))}")
        
        print("-" * 30)
        print(f"Active Fleet: {active_count} / 25 Vehicles")
        # The objective value now includes penalties and risks, not just distance
        print(f"Total Objective Cost: {solution.ObjectiveValue()}")
        print(f"System Status: Optimization cycle complete for {current_hour}:00.")
    else:
        print("\n[CRITICAL] Re-optimization failed: No feasible solution found.")

if __name__ == "__main__":
    # Simulate a rainy morning peak-hour start (Requirement 3)
    run_3hr_cycle(current_hour=9, weather_condition="rain")