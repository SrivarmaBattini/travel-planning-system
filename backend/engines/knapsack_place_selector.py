from typing import List, Dict
from database.place_repository import get_places_by_city, get_places_by_city_and_category

HOURS_PER_DAY = 8

class KnapsackPlaceSelector:
    def __init__(self, interests: List[str], planning_mode: str,
                 tour_spot_prefs: List[str] = None):
        self.interests       = interests
        self.planning_mode   = planning_mode
        self.tour_spot_prefs = tour_spot_prefs or []

    def select_for_city(self, city_id: str, allocated_days: int,
                        budget_slice: float) -> Dict:
        """
        Returns:
          primary_places  — interest-matched places (Tier 1)
          optional_places — notable non-interest places (Tier 2)
        """
        all_places = get_places_by_city(city_id)

        # Separate primary and optional
        primary  = [p for p in all_places if p["category"] in self.interests]
        optional = [p for p in all_places if p["category"] not in self.interests]

        # If tour mode, also include tour spot preferences as secondary primary
        if self.planning_mode == "tour" and self.tour_spot_prefs:
            secondary = [p for p in optional if p["category"] in self.tour_spot_prefs]
            optional  = [p for p in optional if p["category"] not in self.tour_spot_prefs]
            primary   = primary + secondary

        time_budget    = allocated_days * HOURS_PER_DAY
        selected_primary = self._knapsack(primary, budget_slice * 0.8, time_budget * 0.85)

        # Remaining time and budget for optional
        used_time   = sum(p["visitDurationHrs"] for p in selected_primary)
        used_budget = sum(p["entryCost"] for p in selected_primary)
        rem_time    = time_budget - used_time
        rem_budget  = budget_slice - used_budget

        selected_optional = self._knapsack(optional, rem_budget * 0.5, rem_time * 0.7)

        return {
            "primary":  selected_primary,
            "optional": selected_optional
        }

    def _knapsack(self, places: List[dict], budget: float,
                  time_hrs: float) -> List[dict]:
        """
        0/1 Knapsack — dual constraint: entry cost and visit duration.
        Maximizes sum of (rating * interest_match_bonus).
        """
        if not places:
            return []

        # Discretize time into 30-minute slots
        T = int(time_hrs * 2)   # half-hour slots
        BUDGET_UNIT = 50
        B = int(budget / BUDGET_UNIT)

        n = len(places)
        # dp[i][t][b] = max score using first i items
        dp = [[[0.0] * (B + 1) for _ in range(T + 1)] for _ in range(n + 1)]

        for i, place in enumerate(places, 1):
            t_cost = int(place["visitDurationHrs"] * 2)
            b_cost = int(place["entryCost"] / BUDGET_UNIT)
            value  = place["rating"] * (1.2 if place["category"] in self.interests else 1.0)

            for t in range(T + 1):
                for b in range(B + 1):
                    # default: don't include
                    dp[i][t][b] = dp[i-1][t][b]
                    # include
                    if t >= t_cost and b >= b_cost:
                        dp[i][t][b] = max(dp[i][t][b], dp[i-1][t - t_cost][b - b_cost] + value)

        # Backtrack to find selected places
        selected = []
        t, b = T, B
        for i in range(n, 0, -1):
            if dp[i][t][b] != dp[i-1][t][b]:
                place = places[i-1]
                selected.append(place)
                t -= int(place["visitDurationHrs"] * 2)
                b -= int(place["entryCost"] / BUDGET_UNIT)
        
        return selected[::-1]
