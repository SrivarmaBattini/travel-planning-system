from database.connection import places_collection

def get_places_by_city(city_id: str):
    return list(places_collection.find({"cityId": city_id}, {"_id": 0}))

def get_places_by_city_and_category(city_id: str, categories: list):
    return list(places_collection.find(
        {"cityId": city_id, "category": {"$in": categories}},
        {"_id": 0}
    ))

def get_place_by_id(place_id: str):
    return places_collection.find_one({"placeId": place_id}, {"_id": 0})

def insert_place(place: dict):
    places_collection.insert_one(place)

def update_place(place_id: str, data: dict):
    places_collection.update_one({"placeId": place_id}, {"$set": data})

def delete_place(place_id: str):
    places_collection.delete_one({"placeId": place_id})
