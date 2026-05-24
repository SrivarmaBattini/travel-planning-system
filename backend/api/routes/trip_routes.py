from fastapi import APIRouter
from api.schemas.schemas import (
    TripRequest, ValidationResponse,
    TierResponse, CitySelectionRequest, PlanResponse
)
from engines.input_validator    import InputValidator
from engines.city_filter_engine import CityFilterEngine
from engines.dp_itinerary_engine import DPItineraryEngine
from models.models import TripConstraints
from database.city_repository import get_city_by_id, get_all_cities

router = APIRouter(prefix="/trip", tags=["Trip Planning"])

@router.post("/validate", response_model=ValidationResponse)
def validate_inputs(req: TripRequest):
    constraints = TripConstraints(**req.model_dump())
    validator   = InputValidator(constraints)
    warnings    = validator.validate()
    return ValidationResponse(isValid=validator.is_valid(), warnings=warnings)

@router.post("/filter-cities", response_model=TierResponse)
def filter_cities(req: TripRequest):
    constraints = TripConstraints(**req.model_dump())
    engine      = CityFilterEngine(constraints)
    tiers       = engine.filter_and_rank()
    return TierResponse(**tiers)

@router.post("/generate-plans", response_model=PlanResponse)
def generate_plans(req: CitySelectionRequest):
    constraints = TripConstraints(**req.constraints.model_dump())
    
    engine = CityFilterEngine(constraints)
    tiers  = engine.filter_and_rank()
    filtered_cities = tiers["tier1"] + tiers["tier2"] + tiers["tier3"]
    
    if not filtered_cities:
        filtered_cities = get_all_cities()

    must_include_ids = req.selectedCityIds or []

    dp_engine = DPItineraryEngine(constraints, filtered_cities, must_include_ids=must_include_ids, K=req.K)
    plans  = dp_engine.generate_k_best_plans()
    return PlanResponse(plans=plans)
