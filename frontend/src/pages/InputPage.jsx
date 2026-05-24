import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import TripInputForm from "../components/TripInputForm";
import ConflictWarning from "../components/ConflictWarning";
import { useTripPlanning } from "../hooks/useTripPlanning";
import { validateTrip, filterCities } from "../services/tripService";

const STEPS = ["🏖️ 1. Constraints", "🏙️ 2. Select Cities", "⚖️ 3. Compare Plans", "🎒 4. Itinerary"];

export default function InputPage() {
  const nav    = useNavigate();
  const store  = useTripPlanning();
  const [loading,  setLoading]  = useState(false);
  const [warnings, setWarnings] = useState([]);

  const handleSubmit = async (formData) => {
    setLoading(true);
    setWarnings([]);
    try {
      // Step 1: Validate
      const valRes = await validateTrip(formData);
      if (!valRes.isValid) {
        setWarnings(valRes.warnings);
        setLoading(false);
        return;
      }
      
      // Step 2: Fetch and rank cities (User-in-the-loop)
      store.saveConstraints(formData);
      const tiers = await filterCities(formData);
      store.saveTiers(tiers);
      nav("/cities");
    } catch (err) {
      setWarnings(["Server error. Make sure the backend is running on port 8000."]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="hero-section">
      <div className="hero-text">
        <h1 className="hero-title">Discover Your Next Adventure</h1>
        <p className="hero-subtitle">Intelligent constraint-based travel planning made effortless.</p>
      </div>

      <div className="card glass-card hero-card">
        <div className="steps">
          {STEPS.map((s, i) => (
            <div key={i} className={`step ${i === 0 ? "active" : ""}`}>{s}</div>
          ))}
        </div>
        
        <ConflictWarning warnings={warnings} />
        <TripInputForm onSubmit={handleSubmit} loading={loading} />
      </div>
    </div>
  );
}
