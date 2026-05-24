import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from engines.knapsack_place_selector import KnapsackPlaceSelector

SAMPLE_PLACES = [
    {"placeId":"P001","cityId":"C001","name":"Baga Beach",
     "category":"beach","entryCost":0,"visitDurationHrs":2.5,"rating":4.5,
     "bestTimeOfDay":"morning","latitude":15.55,"longitude":73.75},
    {"placeId":"P002","cityId":"C001","name":"Calangute Beach",
     "category":"beach","entryCost":0,"visitDurationHrs":2.0,"rating":4.3,
     "bestTimeOfDay":"morning","latitude":15.54,"longitude":73.75},
    {"placeId":"P003","cityId":"C001","name":"Dudhsagar Falls",
     "category":"adventure","entryCost":400,"visitDurationHrs":3.0,"rating":4.7,
     "bestTimeOfDay":"morning","latitude":15.31,"longitude":74.31},
    {"placeId":"P005","cityId":"C001","name":"Basilica of Bom Jesus",
     "category":"historical","entryCost":0,"visitDurationHrs":1.5,"rating":4.6,
     "bestTimeOfDay":"morning","latitude":15.50,"longitude":73.91},
]

def test_knapsack_selection():
    selector = KnapsackPlaceSelector(
        interests=["beach"], planning_mode="pure"
    )
    # Monkey-patch to avoid DB call
    selector._get_places = lambda city_id: SAMPLE_PLACES
    from engines import knapsack_place_selector as ks
    original = ks.get_places_by_city
    ks.get_places_by_city = lambda cid: SAMPLE_PLACES

    result = selector.select_for_city("C001", allocated_days=2, budget_slice=5000)
    print("Primary places selected:", [p["name"] for p in result["primary"]])
    print("Optional places selected:", [p["name"] for p in result["optional"]])

    ks.get_places_by_city = original

if __name__ == "__main__":
    test_knapsack_selection()
    print("All KnapsackPlaceSelector tests passed.")
