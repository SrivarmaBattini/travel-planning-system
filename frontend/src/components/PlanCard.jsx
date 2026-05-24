import React from "react";
import { formatCurrency } from "../utils/formatters";

export default function PlanCard({ plan, selected, onSelect }) {
  const cities = plan.cities || [];
  return (
    <div
      className={`plan-card ${selected ? "selected" : ""}`}
      onClick={() => onSelect(plan)}
    >
      <div className="plan-id">{plan.planId}</div>
      <div className="plan-meta">
        <span>🏙 <strong>{cities.map(c => c.name).join(" → ")}</strong></span>
        <span>
          💰 Est. Cost: <strong>{formatCurrency(plan.totalCost)}</strong>
          {plan.budgetExceeded && (
            <span style={{ marginLeft: "8px", color: "#f59e0b", fontSize: "0.85rem", fontWeight: 700 }}>
              ⚠️ Exceeds Budget
            </span>
          )}
        </span>
        <span>🎯 Interest Coverage: <strong>{plan.interestCoverage?.toFixed(0)}%</strong></span>
        <span>📅 Days: <strong>{Object.values(plan.dayAllocations || {}).reduce((a,b)=>a+b,0)}</strong></span>
      </div>

      {/* Coverage bar */}
      <div className="coverage-bar-wrap">
        <div className="coverage-label">Interest coverage</div>
        <div className="coverage-bar">
          <div className="coverage-fill" style={{ width: `${plan.interestCoverage || 0}%` }} />
        </div>
      </div>

      {selected && (
        <div style={{ marginTop: 12, color: "#4ade80", fontWeight: 700 }}>✓ Selected</div>
      )}
    </div>
  );
}
