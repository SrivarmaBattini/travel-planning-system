import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import PlanCard from "../components/PlanCard";
import InterCityMap from "../components/InterCityMap";
import { useTripPlanning } from "../hooks/useTripPlanning";
import { selectPlan } from "../services/planService";

const STEPS = ["🏖️ 1. Constraints", "🏙️ 2. Select Cities", "⚖️ 3. Compare Plans", "🎒 4. Itinerary"];

export default function PlanComparisonPage() {
  const nav         = useNavigate();
  const store       = useTripPlanning();
  const plans       = store.loadPlans() || [];
  const constraints = store.loadConstraints();

  const [selected, setSelected] = useState(null);
  const [loading,  setLoading]  = useState(false);
  const [error,    setError]    = useState("");

  const handleSelect = async () => {
    if (!selected) { setError("Please select a plan first."); return; }
    setError("");
    setLoading(true);
    try {
      const itinerary = await selectPlan({ constraints, selectedPlan: selected });
      store.saveItinerary(itinerary);
      nav("/itinerary");
    } catch {
      setError("Failed to build itinerary. Check backend connection.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div className="steps">
        {STEPS.map((s, i) => (
          <div key={i} className={`step ${i === 2 ? "active" : i < 2 ? "done" : ""}`}>{s}</div>
        ))}
      </div>

      <h2 className="page-title">Compare Alternative Plans</h2>
      <p className="text-muted mb-20">
        Our AI automatically generated <strong style={{ color: "#60a5fa" }}>{plans.length}</strong> unique
        travel plans from our entire database based on your interests. Compare and select the one that suits you best.
      </p>

      {plans.length === 0 ? (
        <p className="text-muted">No plans found. Go back and try again.</p>
      ) : (
        <>
          <div className="plans-grid">
            {plans.map((plan) => (
              <PlanCard
                key={plan.planId}
                plan={plan}
                selected={selected?.planId === plan.planId}
                onSelect={setSelected}
              />
            ))}
          </div>

          {/* Show inter-city map for selected plan */}
          {selected && (
            <div className="card mt-20">
              <div className="section-title">Inter-City Route — {selected.planId}</div>
              <InterCityMap cities={selected.cities || []} />
            </div>
          )}
        </>
      )}

      {error && <p style={{ color: "#f87171", margin: "12px 0" }}>{error}</p>}

      <div className="flex-row flex-end mt-20">
        <button className="btn btn-secondary" onClick={() => nav("/")}>← Back</button>
        <button
          className="btn btn-success"
          onClick={handleSelect}
          disabled={loading || !selected}
        >
          {loading ? "Building Itinerary..." : "Confirm Plan & View Itinerary →"}
        </button>
      </div>
    </div>
  );
}
