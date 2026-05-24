import heapq
import math
from typing import List, Dict, Tuple
from models.models import TripConstraints
from database.place_repository import get_places_by_city

BUDGET_UNIT = 500   # discretize budget in units of ₹500
HOURS_PER_DAY = 8

class DPItineraryEngine:
    def __init__(self, constraints: TripConstraints, all_cities: List[dict], must_include_ids: List[str] = None, K: int = 3):
        self.c       = constraints
        self.cities  = all_cities
        self.must_include_ids = must_include_ids or []
        self.K       = K

    # ── Public entry point ─────────────────────────────────────
    def generate_k_best_plans(self) -> List[dict]:
        cities = self.cities
        if not cities:
            return []

        # Pre-compute min days and score per city
        for city in cities:
            city["minDays"] = self._compute_min_days(city["cityId"])
            city["score"]   = self._compute_city_score(city)

        must_include_cities = [c for c in cities if c["cityId"] in self.must_include_ids]
        remaining_cities    = [c for c in cities if c["cityId"] not in self.must_include_ids]

        used_b = sum(int((c["hotelCostPerNight"] * c["minDays"] * (self.c.numPeople or 1)) // BUDGET_UNIT) + 1 for c in must_include_cities)
        used_d = sum(c["minDays"] for c in must_include_cities)
        used_score = sum(c["score"] for c in must_include_cities)
        req_c  = len(must_include_cities)

        rem_b_units = (int(self.c.budget // BUDGET_UNIT)) - used_b
        rem_d = self.c.numDays - used_d
        rem_c = self.c.numCities - req_c

        # If constraints already exceeded on days or cities, fallback
        if rem_d < 0 or rem_c < 0:
            if must_include_cities:
                return [self._build_plan("Plan 1", must_include_cities, used_score)]
            return []

        # Try strict budget first
        strict_b_units = max(0, rem_b_units)
        top_k_combos = self._run_dp(remaining_cities, strict_b_units, rem_d, rem_c)
        
        # If we couldn't get K plans due to budget, run relaxed
        if len(top_k_combos) < self.K:
            relaxed_combos = self._run_dp(remaining_cities, 1000, rem_d, rem_c)
            existing_sets = {tuple(sorted(combo)) for _, combo in top_k_combos}
            for score, combo in relaxed_combos:
                if tuple(sorted(combo)) not in existing_sets:
                    top_k_combos.append((score, combo))
                    existing_sets.add(tuple(sorted(combo)))
                    if len(top_k_combos) >= self.K:
                        break
        
        plans = []
        for idx, (rem_score, rem_combo) in enumerate(top_k_combos):
            plan_name = f"Plan {idx + 1}"
            full_combo = must_include_cities + rem_combo
            full_score = used_score + rem_score
            plans.append(self._build_plan(plan_name, full_combo, full_score))

        if not plans and must_include_cities:
            plans.append(self._build_plan("Plan 1", must_include_cities, used_score))

        return plans

    # ── DP Core ────────────────────────────────────────────────
    def _run_dp(self, rem_cities: List[dict], B: int, D: int, C: int) -> List[Tuple[float, List[dict]]]:
        """Runs a 3D 0/1 Knapsack DP with K-Best max-heap to maximize score within budget, days, and exact max numCities."""
        if B < 0 or D < 0 or C < 0:
            return []

        # dp[b][d][c] = list of (score, tuple(city_ids))
        dp = [[[[ ] for _ in range(C + 1)] for _ in range(D + 1)] for _ in range(B + 1)]
        
        # Base case: 0 items has 1 valid combination of score 0.0 and empty tuple
        for b in range(B + 1):
            for d in range(D + 1):
                dp[b][d][0] = [(0.0, ())]

        for city in rem_cities:
            cost_units = int((city["hotelCostPerNight"] * city["minDays"] * (self.c.numPeople or 1)) // BUDGET_UNIT) + 1
            min_d      = city["minDays"]
            score      = city["score"]
            city_id    = city["cityId"]

            # Loop backwards
            for b in range(B, cost_units - 1, -1):
                for d in range(D, min_d - 1, -1):
                    for c in range(C, 0, -1):
                        candidates = list(dp[b][d][c])
                        
                        for prev_score, prev_combo in dp[b - cost_units][d - min_d][c - 1]:
                            if city_id not in prev_combo:
                                new_score = prev_score + score
                                new_combo = tuple(sorted(prev_combo + (city_id,)))
                                candidates.append((new_score, new_combo))
                        
                        # Keep top K unique combinations
                        unique_candidates = {}
                        for s, combo in candidates:
                            if combo not in unique_candidates or s > unique_candidates[combo]:
                                unique_candidates[combo] = s
                                
                        sorted_candidates = sorted([(s, c) for c, s in unique_candidates.items()], reverse=True)
                        dp[b][d][c] = sorted_candidates[:self.K]

        # Return top K from max budget, max days, max cities
        # Fallback to fewer cities if exactly C is not possible
        for c in range(C, 0, -1):
            if dp[B][D][c]:
                results = []
                for s, combo_ids in dp[B][D][c]:
                    combo_cities = [city for city in rem_cities if city["cityId"] in combo_ids]
                    results.append((s, combo_cities))
                return results
                
        return []

    # ── Plan builder & Smart Routing ───────────────────────────
    def _build_plan(self, plan_id_name: str, cities: List[dict], score: float) -> dict:
        sorted_cities = self._sort_cities_by_distance(cities)
        day_allocs    = self._distribute_days(sorted_cities)
        total_cost    = self._estimate_total_cost(sorted_cities, day_allocs)
        interest_cov  = self._compute_interest_coverage(sorted_cities)

        return {
            "planId":           plan_id_name,
            "cities":           sorted_cities,
            "dayAllocations":   day_allocs,
            "totalCost":        round(total_cost, 2),
            "score":            round(score, 2),
            "interestCoverage": round(interest_cov, 2),
            "budgetExceeded":   total_cost > self.c.budget
        }

    def _sort_cities_by_distance(self, cities: List[dict]) -> List[dict]:
        """Sorts cities geographically starting from the northernmost city to prevent random jumping."""
        if not cities or len(cities) <= 1:
            return cities
            
        unvisited = list(cities)
        # Start with the northernmost city (max latitude) for a logical flow
        start_city = max(unvisited, key=lambda c: c.get("latitude", 0))
        unvisited.remove(start_city)
        
        route = [start_city]
        cur_lat = start_city.get("latitude", 0)
        cur_lng = start_city.get("longitude", 0)
        
        while unvisited:
            nearest = min(unvisited, key=lambda c: self._dist(cur_lat, cur_lng, c.get("latitude", 0), c.get("longitude", 0)))
            route.append(nearest)
            cur_lat = nearest.get("latitude", 0)
            cur_lng = nearest.get("longitude", 0)
            unvisited.remove(nearest)
            
        return route

    def _dist(self, lat1, lng1, lat2, lng2) -> float:
        """Haversine distance in km."""
        R    = 6371
        dlat = math.radians(lat2 - lat1)
        dlng = math.radians(lng2 - lng1)
        a    = (math.sin(dlat/2)**2 +
                math.cos(math.radians(lat1)) *
                math.cos(math.radians(lat2)) *
                math.sin(dlng/2)**2)
        return R * 2 * math.asin(math.sqrt(a))

    # ── Day distribution (greedy) ──────────────────────────────
    def _distribute_days(self, cities: List[dict]) -> Dict[str, int]:
        total_days   = self.c.numDays
        min_days_sum = sum(c["minDays"] for c in cities)
        travel_days  = self._total_travel_days(cities)
        surplus      = total_days - min_days_sum - travel_days

        allocs = {c["cityId"]: c["minDays"] for c in cities}

        if surplus < 0:
            # Conflict resolution: trim days from lower scored cities
            deficit = -surplus
            sorted_cities = sorted(cities, key=lambda x: x["score"])
            for city in sorted_cities:
                if deficit <= 0:
                    break
                can_trim = allocs[city["cityId"]] - 1
                if can_trim > 0:
                    trim_amount = min(math.ceil(deficit), can_trim)
                    allocs[city["cityId"]] -= trim_amount
                    deficit -= trim_amount
        else:
            # Calculate a weighted score for distribution
            # Give a 1.5x multiplier to user-selected 'must-include' cities to prioritize them
            weighted_scores = {}
            for c in cities:
                weight = 1.5 if c["cityId"] in self.must_include_ids else 1.0
                weighted_scores[c["cityId"]] = c["score"] * weight
                
            total_weighted_score = sum(weighted_scores.values()) or 1
            
            for city in cities:
                extra = math.floor(surplus * (weighted_scores[city["cityId"]] / total_weighted_score))
                allocs[city["cityId"]] += extra

        return allocs

    def _total_travel_days(self, cities: List[dict]) -> float:
        travel = 0.0
        for i in range(len(cities) - 1):
            from_id = cities[i]["cityId"]
            to_id   = cities[i + 1]["cityId"]
            t_info  = cities[i].get("travelFrom", {}).get(to_id, {})
            hrs     = t_info.get("timeHrs", 0)
            if hrs > 8:
                travel += 1.0
            elif hrs > 4:
                travel += 0.5
        return travel

    # ── Cost estimate ──────────────────────────────────────────
    def _estimate_total_cost(self, cities: List[dict], allocs: Dict[str, int]) -> float:
        total = 0.0
        for city in cities:
            days  = allocs.get(city["cityId"], city["minDays"])
            total += city["hotelCostPerNight"] * days
            total += 800
        total += 300 * len(cities)
        return total * (self.c.numPeople or 1)

    # ── Interest coverage ──────────────────────────────────────
    def _compute_interest_coverage(self, cities: List[dict]) -> float:
        covered = set()
        for city in cities:
            covered.update(city.get("interestCategories", []))
        user_set = set(self.c.interests)
        if not user_set:
            return 100.0
        return (len(covered & user_set) / len(user_set)) * 100

    # ── Pre-computation helpers ────────────────────────────────
    def _compute_min_days(self, city_id: str) -> int:
        places = get_places_by_city(city_id)
        if not places:
            return 1
        top    = sorted(places, key=lambda p: p["rating"], reverse=True)[:10]
        total_hrs = sum(p["visitDurationHrs"] for p in top)
        return max(1, math.ceil(total_hrs / HOURS_PER_DAY))

    def _compute_city_score(self, city: dict) -> float:
        user_set  = set(self.c.interests)
        city_set  = set(city.get("interestCategories", []))
        match     = len(user_set & city_set) / max(len(user_set), 1)
        rating    = city.get("rating", 4.0) / 5.0
        return round((match * 0.7 + rating * 0.3) * 100, 2)
