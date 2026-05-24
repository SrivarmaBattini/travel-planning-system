import json
from backend.engines.knapsack_place_selector import KnapsackPlaceSelector

selector = KnapsackPlaceSelector(
    interests=["historical", "temples"],
    planning_mode="pure",
    tour_spot_prefs=[]
)
result = selector.select_for_city("C005", 4, 4444)
print("Primary places:", len(result["primary"]))
print("Optional places:", len(result["optional"]))
