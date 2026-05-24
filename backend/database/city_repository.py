from database.connection import cities_collection

def get_all_cities():
    return list(cities_collection.find({}, {"_id": 0}))

def get_cities_by_interest(interests: list):
    return list(cities_collection.find(
        {"interestCategories": {"$in": interests}},
        {"_id": 0}
    ))

def get_city_by_id(city_id: str):
    return cities_collection.find_one({"cityId": city_id}, {"_id": 0})

def insert_city(city: dict):
    cities_collection.insert_one(city)

def update_city(city_id: str, data: dict):
    cities_collection.update_one({"cityId": city_id}, {"$set": data})

def delete_city(city_id: str):
    cities_collection.delete_one({"cityId": city_id})
