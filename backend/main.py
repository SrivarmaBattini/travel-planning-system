from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes.trip_routes  import router as trip_router
from api.routes.plan_routes  import router as plan_router
from api.routes.admin_routes import router as admin_router

app = FastAPI(
    title       = "Travel Planning System API",
    description = "Constraint-based intelligent travel planning using DP, Knapsack and TSP",
    version     = "1.0.0"
)

# Allow React frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins     = ["http://localhost:3000"],
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

app.include_router(trip_router)
app.include_router(plan_router)
app.include_router(admin_router)

@app.get("/")
def root():
    return {"message": "Travel Planning System API is running"}
