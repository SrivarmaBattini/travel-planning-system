import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import DaySchedule from "../components/DaySchedule";
import IntraCityMap from "../components/IntraCityMap";
import { useTripPlanning } from "../hooks/useTripPlanning";
import { formatCurrency } from "../utils/formatters";

const STEPS = ["🏖️ 1. Constraints", "🏙️ 2. Select Cities", "⚖️ 3. Compare Plans", "🎒 4. Itinerary"];

export default function ItineraryPage() {
  const nav       = useNavigate();
  const store     = useTripPlanning();
  const itinerary = store.loadItinerary();

  const [activeCity, setActiveCity] = useState(0);

  if (!itinerary) {
    return (
      <div>
        <p className="text-muted">No itinerary found. Please start from the beginning.</p>
        <button className="btn btn-primary mt-20" onClick={() => nav("/")}>Start Over</button>
      </div>
    );
  }

  const dayPlans   = itinerary.dayPlans || [];
  const uniqueCities = [...new Set(dayPlans.map((d) => d.cityName))];

  // Collect all scheduled places for the active city for map display
  const activeCityName = uniqueCities[activeCity];
  const activePlaces   = dayPlans
    .filter((d) => d.cityName === activeCityName)
    .flatMap((d) => d.scheduledPlaces || []);

  return (
    <div>
      <div className="steps">
        {STEPS.map((s, i) => (
          <div key={i} className={`step ${i === 3 ? "active" : "done"}`}>{s}</div>
        ))}
      </div>

      <h2 className="page-title">Your Itinerary</h2>

      {/* Summary */}
      <div className="card mb-20">
        <div className="flex-row" style={{ flexWrap: "wrap", gap: 24 }}>
          <div>
            <p className="text-muted">Plan ID</p>
            <p style={{ color: "#60a5fa", fontWeight: 700 }}>{itinerary.planId}</p>
          </div>
          <div>
            <p className="text-muted">Total Cost</p>
            <p style={{ color: "#4ade80", fontWeight: 700 }}>{formatCurrency(itinerary.totalCost)}</p>
          </div>
          <div>
            <p className="text-muted">Interest Coverage</p>
            <p style={{ color: "#fbbf24", fontWeight: 700 }}>{itinerary.interestCoverage?.toFixed(0)}%</p>
          </div>
          <div>
            <p className="text-muted">Cities</p>
            <p style={{ color: "#e2e8f0", fontWeight: 700 }}>{uniqueCities.join(" → ")}</p>
          </div>
        </div>
      </div>

      {/* City tabs for map */}
      <div className="section-title">Intra-City Route Maps</div>
      <div className="flex-row mb-20" style={{ flexWrap: "wrap" }}>
        {uniqueCities.map((city, i) => (
          <button
            key={i}
            className={`btn ${activeCity === i ? "btn-primary" : "btn-secondary"}`}
            style={{ marginRight: 8, marginBottom: 8 }}
            onClick={() => setActiveCity(i)}
          >
            {city}
          </button>
        ))}
      </div>

      {activePlaces.length > 0 && (
        <div className="card mb-20">
          <IntraCityMap places={activePlaces} cityName={activeCityName} />
        </div>
      )}

      {/* City-by-city schedule */}
      <div className="section-title">City-by-City Schedule</div>
      <DaySchedule dayPlans={dayPlans} />

      <div className="flex-row flex-end mt-20">
        <button className="btn btn-secondary" onClick={() => nav("/plans")}>← Back to Plans</button>
        <button className="btn btn-primary" onClick={() => nav("/")}>Plan Another Trip</button>
      </div>
    </div>
  );
}
