# Travel Planning System

A constraint-based intelligent travel planning system that treats trip planning as a constrained optimization problem.

---

## Features

- K-Best itinerary generation using multi-dimensional Dynamic Programming
- Tiered city ranking (Tier 1 / 2 / 3) based on interest coverage
- Pure Interest Mode and City Tour Mode
- 0/1 Knapsack for intra-city place selection
- TSP with Nearest Neighbour + 2-opt for route optimization
- Interactive Leaflet.js maps for inter-city and intra-city routes
- Pre-validation layer with conflict detection and actionable warnings

---

## Tech Stack

| Layer     | Technology               |
|-----------|--------------------------|
| Frontend  | React.js + Leaflet.js    |
| Backend   | Python + FastAPI         |
| Database  | MongoDB                  |
| Map Tiles | OpenStreetMap (free)     |

---

## Project Structure

```
travel-planning-system/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── data/               ← JSON datasets
│   ├── database/           ← MongoDB connection + repositories
│   ├── models/             ← Pydantic models
│   ├── engines/            ← All algorithm engines
│   ├── api/                ← FastAPI routes + schemas
│   ├── scripts/            ← Data loading script
│   └── tests/              ← Unit tests per engine
└── frontend/
    ├── package.json
    ├── public/
    └── src/
        ├── pages/          ← 4 main pages
        ├── components/     ← Reusable UI components
        ├── services/       ← API call functions
        ├── hooks/          ← Custom React hooks
        └── utils/          ← Formatters and map helpers
```

---

## Setup and Run

### Prerequisites
- Python 3.10+
- Node.js 18+
- MongoDB running locally on port 27017

---

### Step 1 — Start MongoDB

Make sure MongoDB is running on your machine:

```bash
mongod
```

---

### Step 2 — Backend Setup

```bash
cd backend
pip install -r requirements.txt
python scripts/load_data.py
uvicorn main:app --reload --port 8000
```

Backend runs at: http://localhost:8000

API docs available at: http://localhost:8000/docs

---

### Step 3 — Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at: http://localhost:3000

---

## API Endpoints

| Method | Endpoint                | Description                          |
|--------|-------------------------|--------------------------------------|
| POST   | /trip/validate          | Validate user input constraints      |
| POST   | /trip/filter-cities     | Filter and rank cities by interest   |
| POST   | /trip/generate-plans    | Generate K-best itinerary plans      |
| POST   | /plan/select            | Select a plan and build full itinerary |
| GET    | /admin/cities           | Get all cities                       |
| POST   | /admin/cities           | Add a city                           |
| PUT    | /admin/cities/{id}      | Update a city                        |
| DELETE | /admin/cities/{id}      | Delete a city                        |
| GET    | /admin/cities/{id}/places | Get places for a city              |
| POST   | /admin/places           | Add a place                          |
| PUT    | /admin/places/{id}      | Update a place                       |
| DELETE | /admin/places/{id}      | Delete a place                       |

---

## Running Tests

```bash
cd backend
python tests/test_validator.py
python tests/test_city_filter.py
python tests/test_dp_engine.py
python tests/test_knapsack.py
python tests/test_tsp.py
```

---

## Dataset

The dataset covers:
- Country: India
- States: Goa, Rajasthan, Maharashtra, Tamil Nadu, Kerala
- Cities: 10 cities
- Places: 47 tourist places across all cities
- Interest categories: beach, adventure, historical, devotional, nature

To reload data into MongoDB:

```bash
cd backend
python scripts/load_data.py
```
