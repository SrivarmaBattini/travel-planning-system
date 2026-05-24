from models.models import TripConstraints, City
from database.city_repository import get_cities_by_interest
from typing import List, Dict

class CityFilterEngine:
    def __init__(self, constraints: TripConstraints):
        self.c = constraints

    def filter_and_rank(self) -> Dict[str, List[dict]]:
        """
        Returns cities grouped into Tier 1, Tier 2, Tier 3
        based on interest + tour spot coverage score.
        """
        raw_cities = get_cities_by_interest(self.c.interests)
        scored     = []

        for city in raw_cities:
            score = self._compute_score(city)
            city["interestScore"] = round(score, 2)
            city["tier"]          = self._assign_tier(score)
            scored.append(city)

        scored.sort(key=lambda x: x["interestScore"], reverse=True)

        tiers = {"tier1": [], "tier2": [], "tier3": []}
        for city in scored:
            tiers[city["tier"]].append(city)

        return tiers

    def _compute_score(self, city: dict) -> float:
        user_interests  = set(self.c.interests)
        city_interests  = set(city.get("interestCategories", []))
        tour_spots      = set(self.c.tourSpotPreferences or [])

        # Interest coverage weight 0.6
        interest_match  = len(user_interests & city_interests) / max(len(user_interests), 1)

        # Tour spot coverage weight 0.3
        if tour_spots:
            tour_match  = len(tour_spots & city_interests) / len(tour_spots)
        else:
            tour_match  = 1.0

        # Rating weight 0.1 (normalize to 0-1)
        rating_norm     = city.get("rating", 4.0) / 5.0

        score = (interest_match * 0.6) + (tour_match * 0.3) + (rating_norm * 0.1)
        return score * 100

    def _assign_tier(self, score: float) -> str:
        if score >= 80:
            return "tier1"
        elif score >= 50:
            return "tier2"
        else:
            return "tier3"
