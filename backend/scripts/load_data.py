"""
Run this script once to load cities.json and places.json into MongoDB.
Usage: python scripts/load_data.py
"""
import json
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from database.connection import cities_collection, places_collection

def load_cities():
    path = os.path.join(os.path.dirname(__file__), "../data/cities.json")
    with open(path, "r") as f:
        cities = json.load(f)
    cities_collection.drop()
    cities_collection.insert_many(cities)
    print(f"Loaded {len(cities)} cities into MongoDB.")

def load_places():
    path = os.path.join(os.path.dirname(__file__), "../data/places.json")
    with open(path, "r") as f:
        places = json.load(f)
    places_collection.drop()
    places_collection.insert_many(places)
    print(f"Loaded {len(places)} places into MongoDB.")

if __name__ == "__main__":
    print("Loading data into MongoDB...")
    load_cities()
    load_places()
    print("Done. Database is ready.")
