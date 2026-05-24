import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from models.models import TripConstraints
from engines.city_filter_engine import CityFilterEngine

def test_filter_beach():
    c = TripConstraints(
        country="India", budget=20000, numDays=7,
        numCities=3, interests=["beach"],
        planningMode="pure"
    )
    engine = CityFilterEngine(c)
    tiers  = engine.filter_and_rank()
    total  = len(tiers["tier1"]) + len(tiers["tier2"]) + len(tiers["tier3"])
    print(f"test_filter_beach — Total cities found: {total}")
    print("  Tier1:", [c["name"] for c in tiers["tier1"]])
    print("  Tier2:", [c["name"] for c in tiers["tier2"]])
    print("  Tier3:", [c["name"] for c in tiers["tier3"]])

def test_filter_historical():
    c = TripConstraints(
        country="India", budget=20000, numDays=7,
        numCities=3, interests=["historical"],
        planningMode="pure"
    )
    engine = CityFilterEngine(c)
    tiers  = engine.filter_and_rank()
    print(f"test_filter_historical — Tier1: {[c['name'] for c in tiers['tier1']]}")

if __name__ == "__main__":
    test_filter_beach()
    test_filter_historical()
    print("All CityFilterEngine tests passed.")
