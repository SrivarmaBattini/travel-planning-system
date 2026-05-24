import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import CityTierList from "../components/CityTierList";
import { useTripPlanning } from "../hooks/useTripPlanning";
import { generatePlans } from "../services/tripService";

const STEPS = ["🏖️ 1. Constraints", "🏙️ 2. Select Cities", "⚖️ 3. Compare Plans", "🎒 4. Itinerary"];

export default function CityRankingPage() {
  const nav         = useNavigate();
  const store       = useTripPlanning();
  const tiers       = store.loadTiers() || { tier1: [], tier2: [], tier3: [] };
  const constraints = store.loadConstraints();

  const [selectedIds, setSelectedIds] = useState([]);
  const [loading, setLoading]         = useState(false);
  const [error, setError]             = useState("");

  const toggleCity = (city) => {
    setSelectedIds((prev) =>
      prev.includes(city.cityId)
        ? prev.filter((id) => id !== city.cityId)
        : [...prev, city.cityId]
    );
  };

  const handleGenerate = async () => {
    if (selectedIds.length > (constraints?.numCities || 1)) {
      setError(`You can only select up to ${constraints?.numCities} must-include cities.`);
      return;
    }
    setError("");
    setLoading(true);
    try {
      const res = await generatePlans({
        constraints,
        selectedCityIds: selectedIds,
        K: 3,
      });
      store.saveSelectedCities(selectedIds);
      store.savePlans(res.plans);
      nav("/plans");
    } catch {
      setError("Failed to generate plans. Check backend connection.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div className="steps">
        {STEPS.map((s, i) => (
          <div key={i} className={`step ${i === 1 ? "active" : i < 1 ? "done" : ""}`}>{s}</div>
        ))}
      </div>
      <h2 className="page-title">Select Your Cities</h2>
      <p className="text-muted mb-20">
        Cities are ranked by how well they match your interests.
        Select any cities you <strong>definitely</strong> want to visit (Optional, up to <strong style={{ color: "#60a5fa" }}>{constraints?.numCities}</strong>).
        You selected <strong style={{ color: "#4ade80" }}>{selectedIds.length}</strong>.
      </p>

      <CityTierList tiers={tiers} selectedIds={selectedIds} onToggle={toggleCity} />

      {error && <p style={{ color: "#f87171", marginBottom: 12 }}>{error}</p>}

      <div className="flex-row flex-end mt-20">
        <button className="btn btn-secondary" onClick={() => nav("/")}>← Back</button>
        <button
          className="btn btn-primary"
          onClick={handleGenerate}
          disabled={loading}
        >
          {loading ? "Generating Plans..." : "Generate K-Best Plans →"}
        </button>
      </div>
    </div>
  );
}
