import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from models.models import TripConstraints
from engines.dp_itinerary_engine import DPItineraryEngine

SAMPLE_CITIES = [
    {"cityId": "C001", "name": "Goa",         "interestCategories": ["beach","adventure"],
     "hotelCostPerNight": 2000, "latitude": 15.29, "longitude": 74.12,
     "minDays": 3, "score": 85, "travelFrom": {}},
    {"cityId": "C006", "name": "Pondicherry",  "interestCategories": ["beach","historical"],
     "hotelCostPerNight": 1200, "latitude": 11.94, "longitude": 79.80,
     "minDays": 2, "score": 75, "travelFrom": {}},
    {"cityId": "C010", "name": "Varkala",      "interestCategories": ["beach","devotional"],
     "hotelCostPerNight": 1000, "latitude": 8.73,  "longitude": 76.71,
     "minDays": 1, "score": 65, "travelFrom": {}},
    {"cityId": "C007", "name": "Mahabalipuram","interestCategories": ["beach","historical"],
     "hotelCostPerNight": 900, "latitude": 12.62,  "longitude": 80.19,
     "minDays": 1, "score": 60, "travelFrom": {}},
]

def test_generate_plans():
    c = TripConstraints(
        country="India", budget=25000, numDays=7,
        numCities=3, interests=["beach"],
        planningMode="pure"
    )
    engine = DPItineraryEngine(c, SAMPLE_CITIES, K=3)
    plans  = engine.generate_k_best_plans()
    print(f"test_generate_plans — {len(plans)} plans generated")
    for p in plans:
        print(f"  {p['planId']} | cities: {[c['name'] for c in p['cities']]} "
              f"| cost: ₹{p['totalCost']} | score: {p['score']}")

if __name__ == "__main__":
    test_generate_plans()
    print("All DPItineraryEngine tests passed.")
