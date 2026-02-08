import numpy as np
from ortools.constraint_solver import pywrapcp, routing_enums_pb2
from src.domain.perishables import calculate_spoilage_penalty
from src.domain.objective import total_cost_function

class LogisticsEngine:
    def __init__(self, distance_matrix, num_vehicles=25, fuel_price_mod=1.0):
        self.distance_matrix = distance_matrix
        self.num_vehicles = num_vehicles
        self.fuel_price_mod = fuel_price_mod
        self.manager = pywrapcp.RoutingIndexManager(len(distance_matrix), num_vehicles, 0)
        self.routing = pywrapcp.RoutingModel(self.manager)

    def solve(self):
        # 1. Define Cost (Distance * Fuel)
        def distance_callback(from_index, to_index):
            from_node = self.manager.IndexToNode(from_index)
            to_node = self.manager.IndexToNode(to_index)
            # Apply fuel volatility here
            return int(self.distance_matrix[from_node][to_node] * self.fuel_price_mod)

        transit_callback_index = self.routing.RegisterTransitCallback(distance_callback)
        self.routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

        # 2. HARD CONSTRAINT: Time Windows (Requirement 2)
        # 360 minutes = 6 hours max per vehicle. 
        # This FORCES the solver to use more vehicles if the route is too long.
        self.routing.AddDimension(
            transit_callback_index,
            30,  # slack (waiting time)
            360, # MAX TRAVEL TIME (6 hours)
            True, 
            'Time'
        )

        # 3. HARD CONSTRAINT: Heterogeneous Capacity (Requirement 1)
        # Heavy (2000kg), Medium (800kg), Light (150kg)
        capacities = [2000]*10 + [800]*10 + [150]*5
        
        def demand_callback(from_index):
            return 50 # Assume average 50kg per delivery zone
            
        demand_id = self.routing.RegisterUnaryTransitCallback(demand_callback)
        self.routing.AddDimensionWithVehicleCapacity(
            demand_id, 0, capacities, True, 'Capacity'
        )

        # 4. Search Parameters (Guided Local Search)
        search_params = pywrapcp.DefaultRoutingSearchParameters()
        search_params.local_search_metaheuristic = (
            routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH)
        search_params.time_limit.seconds = 10 # Allow search for 10 seconds

        return self.routing.SolveWithParameters(search_params)

    def get_routes(self, solution):
        routes = []
        for route_nbr in range(self.num_vehicles):
            index = self.routing.Start(route_nbr)
            route = []
            while not self.routing.IsEnd(index):
                route.append(self.manager.IndexToNode(index))
                index = solution.Value(self.routing.NextVar(index))
            route.append(self.manager.IndexToNode(index))
            routes.append(route)
        return routes