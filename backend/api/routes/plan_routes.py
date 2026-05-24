from fastapi import APIRouter
from api.schemas.schemas import PlanSelectionRequest, ItineraryResponse
from engines.knapsack_place_selector import KnapsackPlaceSelector
from engines.tsp_route_optimizer     import TSPRouteOptimizer
from models.models import TripConstraints

router = APIRouter(prefix="/plan", tags=["Plan Selection"])


@router.post("/select", response_model=ItineraryResponse)
def select_plan(req: PlanSelectionRequest):
    """
    After user selects one plan from K-best,
    run Knapsack + TSP for every city and return
    the full detailed itinerary.
    """
    constraints = TripConstraints(**req.constraints.model_dump())
    plan        = req.selectedPlan
    cities      = plan.get("cities", [])
    day_allocs  = plan.get("dayAllocations", {})

    # Budget distributed equally per city per day
    budget_per_day = constraints.budget / max(constraints.numDays, 1)

    day_plans    = []
    day_counter  = 1

    for city in cities:
        city_id   = city["cityId"]
        days_here = day_allocs.get(city_id, 1)
        budget_slice = budget_per_day * days_here

        # --- Place Selection (Knapsack) ---
        selector = KnapsackPlaceSelector(
            interests       = constraints.interests,
            planning_mode   = constraints.planningMode,
            tour_spot_prefs = constraints.tourSpotPreferences
        )
        # Pass the budget per person to the knapsack algorithm
        result = selector.select_for_city(city_id, days_here, budget_slice / max(constraints.numPeople or 1, 1))

        primary_places  = result["primary"]
        optional_places = result["optional"]
        all_selected    = primary_places + optional_places

        # --- Route Optimization (TSP) ---
        optimizer = TSPRouteOptimizer(
            places    = all_selected,
            start_lat = city.get("latitude"),
            start_lng = city.get("longitude")
        )
        scheduled = optimizer.optimize(num_days=days_here)

        # Tag layers
        primary_ids = {p["placeId"] for p in primary_places}
        for sp in scheduled:
            sp["layer"] = "primary" if sp["placeId"] in primary_ids else "optional"

        # Total cost for the city across all people
        total_city_cost = sum(p["entryCost"] for p in all_selected) * (constraints.numPeople or 1)
        total_city_cost += city.get("hotelCostPerNight", 1000) * days_here * (constraints.numPeople or 1)

        day_plans.append({
            "dayNumber":       day_counter,
            "cityId":          city_id,
            "cityName":        city.get("name", ""),
            "days":            days_here,
            "scheduledPlaces": scheduled,
            "dailyCost":       total_city_cost
        })
        day_counter += days_here

    return ItineraryResponse(
        planId           = plan.get("planId", "PLAN-001"),
        dayPlans         = day_plans,
        totalCost        = plan.get("totalCost", 0),
        interestCoverage = plan.get("interestCoverage", 0)
    )
