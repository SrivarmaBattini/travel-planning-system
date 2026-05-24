import math
from typing import List, Dict

# Best time of day ordering (earlier = higher priority in morning slot)
TIME_ORDER = {"morning": 0, "afternoon": 1, "evening": 2}

START_HOUR = 9   # 9:00 AM

class TSPRouteOptimizer:
    def __init__(self, places: List[dict], start_lat: float = None,
                 start_lng: float = None):
        self.places    = places
        self.start_lat = start_lat or (places[0]["latitude"]  if places else 0)
        self.start_lng = start_lng or (places[0]["longitude"] if places else 0)

    def _get_time_bucket(self, category: str) -> str:
        category = category.lower()
        if category in ["beach", "nature", "viewpoints", "adventure"]:
            return "morning"
        elif category in ["historical", "museums"]:
            return "afternoon"
        elif category in ["devotional", "temples", "markets", "food streets"]:
            return "evening"
        return "morning" # Default

    def optimize(self, num_days: int = 1) -> List[dict]:
        """Returns ordered list of places with arrivalTime and dayOffset."""
        if not self.places:
            return []

        # 1. Bucket places
        buckets = {"morning": [], "afternoon": [], "evening": []}
        for p in self.places:
            b = self._get_time_bucket(p.get("category", ""))
            buckets[b].append(p)

        # 2. Run TSP within each bucket and concatenate
        final_route = []
        cur_lat = self.start_lat
        cur_lng = self.start_lng

        for b in ["morning", "afternoon", "evening"]:
            if not buckets[b]: continue
            
            b_route = self._nearest_neighbour(buckets[b], cur_lat, cur_lng)
            b_route = self._two_opt(b_route)
            
            final_route.extend(b_route)
            cur_lat = final_route[-1]["latitude"]
            cur_lng = final_route[-1]["longitude"]

        return self._assign_times(final_route, num_days)

    # ── Nearest Neighbour Heuristic ────────────────────────────
    def _nearest_neighbour(self, places: List[dict], start_lat: float, start_lng: float) -> List[dict]:
        unvisited = places[:]
        route     = []
        cur_lat   = start_lat
        cur_lng   = start_lng

        while unvisited:
            nearest = min(unvisited,
                          key=lambda p: self._dist(cur_lat, cur_lng,
                                                    p["latitude"], p["longitude"]))
            route.append(nearest)
            cur_lat = nearest["latitude"]
            cur_lng = nearest["longitude"]
            unvisited.remove(nearest)
        return route

    # ── 2-opt Improvement ─────────────────────────────────────
    def _two_opt(self, route: List[dict]) -> List[dict]:
        best     = route[:]
        improved = True
        while improved:
            improved = False
            for i in range(1, len(best) - 1):
                for j in range(i + 1, len(best)):
                    new_route = best[:i] + best[i:j+1][::-1] + best[j+1:]
                    if self._total_distance(new_route) < self._total_distance(best):
                        best     = new_route
                        improved = True
        return best

    # ── Assign timed schedule ─────────────────────────────────
    def _assign_times(self, route: List[dict], num_days: int = 1) -> List[dict]:
        scheduled = []
        day_index = 0
        current_hour   = START_HOUR
        current_minute = 0

        for place in route:
            bucket = self._get_time_bucket(place.get("category", ""))
            
            # Fast forward time if needed based on bucket
            if bucket == "afternoon" and current_hour < 13:
                current_hour = 13
                current_minute = 0
            elif bucket == "evening" and current_hour < 17:
                current_hour = 17
                current_minute = 0
            
            # If current time is late, roll over to the next day
            if current_hour >= 18 and day_index < num_days - 1:
                day_index += 1
                current_hour = START_HOUR
                current_minute = 0

            arrival = f"{current_hour:02d}:{current_minute:02d}"
            duration_mins = int(place["visitDurationHrs"] * 60)

            scheduled.append({
                **place,
                "arrivalTime":   arrival,
                "durationMins":  duration_mins,
                "dayOffset":     day_index,
                "layer":         "primary"   # caller can override to "optional"
            })

            current_hour   += int((current_minute + duration_mins) // 60)
            current_minute  = (current_minute + duration_mins) % 60

            # Add 20 min travel buffer between places
            current_minute += 20
            if current_minute >= 60:
                current_hour  += 1
                current_minute -= 60

            # Lunch break at 13:00 (30 min)
            if current_hour == 13 and current_minute < 30:
                current_minute = 30

        return scheduled

    # ── Distance helpers ──────────────────────────────────────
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

    def _total_distance(self, route: List[dict]) -> float:
        total = self._dist(self.start_lat, self.start_lng,
                           route[0]["latitude"], route[0]["longitude"])
        for i in range(len(route) - 1):
            total += self._dist(route[i]["latitude"],   route[i]["longitude"],
                                route[i+1]["latitude"], route[i+1]["longitude"])
        return total
