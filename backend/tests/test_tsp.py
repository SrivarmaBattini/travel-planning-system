import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from engines.tsp_route_optimizer import TSPRouteOptimizer

SAMPLE_PLACES = [
    {"placeId":"P001","name":"Baga Beach",    "category":"beach",
     "entryCost":0, "visitDurationHrs":2.5, "rating":4.5,
     "bestTimeOfDay":"morning","latitude":15.5524,"longitude":73.7528},
    {"placeId":"P002","name":"Calangute Beach","category":"beach",
     "entryCost":0, "visitDurationHrs":2.0, "rating":4.3,
     "bestTimeOfDay":"morning","latitude":15.5440,"longitude":73.7553},
    {"placeId":"P005","name":"Basilica",       "category":"historical",
     "entryCost":0, "visitDurationHrs":1.5, "rating":4.6,
     "bestTimeOfDay":"morning","latitude":15.5009,"longitude":73.9116},
    {"placeId":"P003","name":"Dudhsagar Falls","category":"adventure",
     "entryCost":400,"visitDurationHrs":3.0, "rating":4.7,
     "bestTimeOfDay":"morning","latitude":15.3144,"longitude":74.3144},
]

def test_tsp_route():
    optimizer = TSPRouteOptimizer(SAMPLE_PLACES, start_lat=15.55, start_lng=73.76)
    route     = optimizer.optimize()
    print("TSP optimized route:")
    for stop in route:
        print(f"  {stop['arrivalTime']} — {stop['name']} ({stop['durationMins']} mins)")

def test_single_place():
    optimizer = TSPRouteOptimizer([SAMPLE_PLACES[0]])
    route     = optimizer.optimize()
    assert len(route) == 1
    print("test_single_place PASSED")

if __name__ == "__main__":
    test_tsp_route()
    test_single_place()
    print("All TSPRouteOptimizer tests passed.")
