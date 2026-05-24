import React from "react";
import { formatCurrency } from "../utils/formatters";

function CityCard({ city, selected, onToggle }) {
  return (
    <div
      className={`city-card ${selected ? "selected" : ""}`}
      onClick={() => onToggle(city)}
    >
      <div className="city-name">{city.name}</div>
      <div className="city-state">{city.state}</div>
      <div className="city-interests">
        {(city.interestCategories || []).map((cat) => (
          <span className="interest-chip" key={cat}>{cat}</span>
        ))}
      </div>
      <div className="city-score">Score: {city.interestScore}%</div>
      <div className="city-cost">Hotel: {formatCurrency(city.hotelCostPerNight)}/night</div>
      {selected && <div style={{ color: "#4ade80", marginTop: 6, fontSize: "0.8rem" }}>✓ Selected</div>}
    </div>
  );
}

export default function CityTierList({ tiers, selectedIds, onToggle }) {
  const tierInfo = [
    { key: "tier1", label: "Tier 1 — Best Match", cls: "tier1" },
    { key: "tier2", label: "Tier 2 — Partial Match", cls: "tier2" },
    { key: "tier3", label: "Tier 3 — Beach Focus Only", cls: "tier3" },
  ];

  return (
    <div>
      {tierInfo.map(({ key, label, cls }) => {
        const cities = tiers[key] || [];
        if (cities.length === 0) return null;
        return (
          <div key={key} className="mb-20">
            <div className="section-title">
              <span className={`tier-badge ${cls}`}>{label}</span>
            </div>
            <div className="cities-grid">
              {cities.map((city) => (
                <CityCard
                  key={city.cityId}
                  city={city}
                  selected={selectedIds.includes(city.cityId)}
                  onToggle={onToggle}
                />
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}
