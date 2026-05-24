import json
from typing import List

class KnapsackPlaceSelector:
    def __init__(self, interests: List[str]):
        self.interests = interests

    def _knapsack(self, places: List[dict], budget: float, time_hrs: float) -> List[dict]:
        if not places:
            return []

        T = int(time_hrs * 2)   # half-hour slots
        BUDGET_UNIT = 50
        B = int(budget / BUDGET_UNIT)

        n = len(places)
        dp = [[[0.0] * (B + 1) for _ in range(T + 1)] for _ in range(n + 1)]

        for i, place in enumerate(places, 1):
            t_cost = int(place["visitDurationHrs"] * 2)
            b_cost = int(place["entryCost"] / BUDGET_UNIT)
            value  = place["rating"] * (1.2 if place["category"] in self.interests else 1.0)

            for t in range(T + 1):
                for b in range(B + 1):
                    dp[i][t][b] = dp[i-1][t][b]
                    if t >= t_cost and b >= b_cost:
                        dp[i][t][b] = max(dp[i][t][b], dp[i-1][t - t_cost][b - b_cost] + value)

        selected = []
        t, b = T, B
        for i in range(n, 0, -1):
            if dp[i][t][b] != dp[i-1][t][b]:
                place = places[i-1]
                selected.append(place)
                t -= int(place["visitDurationHrs"] * 2)
                b -= int(place["entryCost"] / BUDGET_UNIT)
        
        return selected[::-1]

selector = KnapsackPlaceSelector(["historical", "temples"])
places = [
    {"name": "Mehrangarh Fort", "visitDurationHrs": 3, "entryCost": 200, "rating": 4.8, "category": "historical"},
    {"name": "Umaid Bhawan", "visitDurationHrs": 2, "entryCost": 100, "rating": 4.5, "category": "historical"},
    {"name": "Mandore", "visitDurationHrs": 2, "entryCost": 0, "rating": 4.2, "category": "nature"}
]
res = selector._knapsack(places, 3555, 27)
print("Selected:", [p["name"] for p in res])
