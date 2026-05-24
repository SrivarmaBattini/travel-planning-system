from models.models import TripConstraints
from database.city_repository import get_cities_by_interest

class InputValidator:
    def __init__(self, constraints: TripConstraints):
        self.c = constraints
        self.warnings = []

    def validate(self):
        self._check_days()
        self._check_budget()
        self._check_interest_availability()
        self._check_interests_vs_days()
        return self.warnings

    def is_valid(self):
        return len(self.warnings) == 0

    def _check_days(self):
        # Each city needs min 1 day + travel gap between cities
        min_days_needed = self.c.numCities + (self.c.numCities - 1)
        if self.c.numDays < min_days_needed:
            self.warnings.append(
                f"You need at least {min_days_needed} days for {self.c.numCities} cities "
                f"(1 day per city + travel days). You gave {self.c.numDays} days. "
                f"Consider reducing cities to {self.c.numDays // 2} or increasing days."
            )

    def _check_budget(self):
        # Minimum estimate: cheapest hotel * days + basic travel
        min_hotel      = 800 * self.c.numDays
        min_travel     = 500 * (self.c.numCities - 1)
        min_entry_cost = 200
        min_budget     = min_hotel + min_travel + min_entry_cost
        if self.c.budget < min_budget:
            self.warnings.append(
                f"Minimum estimated budget for {self.c.numCities} cities "
                f"over {self.c.numDays} days is ₹{min_budget}. "
                f"Your budget ₹{self.c.budget} may be insufficient."
            )

    def _check_interest_availability(self):
        matching_cities = get_cities_by_interest(self.c.interests)
        if len(matching_cities) < self.c.numCities:
            self.warnings.append(
                f"Only {len(matching_cities)} cities match your interests "
                f"{self.c.interests}. You requested {self.c.numCities} cities. "
                f"Consider expanding interests or reducing city count."
            )

    def _check_interests_vs_days(self):
        if len(self.c.interests) > self.c.numDays:
            self.warnings.append(
                f"You selected {len(self.c.interests)} interests but have only "
                f"{self.c.numDays} days. Consider reducing interests or increasing days "
                f"for meaningful coverage."
            )
