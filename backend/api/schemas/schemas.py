from pydantic import BaseModel
from typing import List, Optional, Dict, Any

# ── Requests ──────────────────────────────────────────────────
class TripRequest(BaseModel):
    country: str
    budget: float
    numDays: int
    numCities: int
    interests: List[str]
    planningMode: str                          # "pure" or "tour"
    tourSpotPreferences: Optional[List[str]] = []
    numPeople: Optional[int] = 1

class CitySelectionRequest(BaseModel):
    constraints: TripRequest
    selectedCityIds: Optional[List[str]] = []
    K: Optional[int] = 3

class PlanSelectionRequest(BaseModel):
    constraints: TripRequest
    selectedPlan: Dict[str, Any]

# ── Responses ─────────────────────────────────────────────────
class ValidationResponse(BaseModel):
    isValid: bool
    warnings: List[str]

class TierResponse(BaseModel):
    tier1: List[Dict]
    tier2: List[Dict]
    tier3: List[Dict]

class PlanResponse(BaseModel):
    plans: List[Dict]

class ItineraryResponse(BaseModel):
    planId: str
    dayPlans: List[Dict]
    totalCost: float
    interestCoverage: float
