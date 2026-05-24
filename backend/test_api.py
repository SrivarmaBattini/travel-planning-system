import requests
import json

data = {
    "constraints": {
        "country": "India",
        "budget": 20000,
        "numDays": 18,
        "numCities": 4,
        "interests": ["historical", "temples"],
        "planningMode": "pure"
    },
    "selectedPlan": {
        "cities": [
            {"cityId": "C005", "name": "Jodhpur", "latitude": 26.2, "longitude": 73.0, "hotelCostPerNight": 1000},
            {"cityId": "C009", "name": "Munnar", "latitude": 10.0, "longitude": 77.0, "hotelCostPerNight": 1000}
        ],
        "dayAllocations": {"C005": 4, "C009": 5}
    }
}
r = requests.post("http://localhost:8001/plan/select", json=data)
print(json.dumps(r.json(), indent=2))
