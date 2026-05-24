from fastapi import APIRouter, HTTPException
from database.city_repository  import (get_all_cities, get_city_by_id,
                                        insert_city, update_city, delete_city)
from database.place_repository import (get_places_by_city, get_place_by_id,
                                        insert_place, update_place, delete_place)

router = APIRouter(prefix="/admin", tags=["Admin"])

# ── City endpoints ────────────────────────────────────────────
@router.get("/cities")
def list_cities():
    return get_all_cities()

@router.get("/cities/{city_id}")
def get_city(city_id: str):
    city = get_city_by_id(city_id)
    if not city:
        raise HTTPException(status_code=404, detail="City not found")
    return city

@router.post("/cities")
def add_city(city: dict):
    insert_city(city)
    return {"message": "City added successfully"}

@router.put("/cities/{city_id}")
def edit_city(city_id: str, data: dict):
    update_city(city_id, data)
    return {"message": "City updated successfully"}

@router.delete("/cities/{city_id}")
def remove_city(city_id: str):
    delete_city(city_id)
    return {"message": "City deleted successfully"}

# ── Place endpoints ───────────────────────────────────────────
@router.get("/cities/{city_id}/places")
def list_places(city_id: str):
    return get_places_by_city(city_id)

@router.get("/places/{place_id}")
def get_place(place_id: str):
    place = get_place_by_id(place_id)
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")
    return place

@router.post("/places")
def add_place(place: dict):
    insert_place(place)
    return {"message": "Place added successfully"}

@router.put("/places/{place_id}")
def edit_place(place_id: str, data: dict):
    update_place(place_id, data)
    return {"message": "Place updated successfully"}

@router.delete("/places/{place_id}")
def remove_place(place_id: str):
    delete_place(place_id)
    return {"message": "Place deleted successfully"}
