from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME   = "travel_planning"

client = MongoClient(MONGO_URL)
db     = client[DB_NAME]

cities_collection = db["cities"]
places_collection = db["places"]
