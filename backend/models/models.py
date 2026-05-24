from pydantic import BaseModel
from typing import List, Optional, Dict

# ── User / Trip Constraints ────────────────────────────────────
class TripConstraints(BaseModel):
    country: str
    budget: float
    numDays: int
    numCities: int
    interests: List[str]
    planningMode: str           # "pure" or "tour"
    tourSpotPreferences: Optional[List[str]] = []
    startingCity: Optional[str] = None
    numPeople: Optional[int] = 1

# ── City ──────────────────────────────────────────────────────
class TravelInfo(BaseModel):
    cost: float
    timeHrs: float

class City(BaseModel):
    cityId: str
    name: str
    state: str
    country: str
    interestCategories: List[str]
    hotelCostPerNight: float
    latitude: float
    longitude: float
    minDays: int
    travelFrom: Dict[str, TravelInfo]

# ── Place ─────────────────────────────────────────────────────
class Place(BaseModel):
    placeId: str
    cityId: str
    name: str
    category: str
    entryCost: float
    visitDurationHrs: float
    rating: float
    bestTimeOfDay: str          # morning / afternoon / evening
    latitude: float
    longitude: float

# ── DayPlan ───────────────────────────────────────────────────
class ScheduledPlace(BaseModel):
    place: Place
    arrivalTime: str
    layer: str                  # "primary" or "optional"

class DayPlan(BaseModel):
    dayNumber: int
    cityId: str
    cityName: str
    scheduledPlaces: List[ScheduledPlace]
    dailyCost: float

# ── Itinerary ─────────────────────────────────────────────────
class Itinerary(BaseModel):
    planId: str
    cities: List[City]
    dayAllocations: Dict[str, int]   # cityId -> days
    totalCost: float
    score: float
    interestCoverage: float
    dayPlans: Optional[List[DayPlan]] = []
