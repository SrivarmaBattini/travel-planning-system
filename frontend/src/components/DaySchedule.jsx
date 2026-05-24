import React from "react";
import PlaceCard from "./PlaceCard";
import { formatCurrency } from "../utils/formatters";

export default function DaySchedule({ dayPlans }) {
  if (!dayPlans || dayPlans.length === 0)
    return <p className="text-muted">No schedule available.</p>;

  return (
    <div>
      {dayPlans.map((dp, idx) => (
        <div className="day-block" key={idx}>
          <div className="day-header">
            <h3>{dp.cityName.toUpperCase()} ({dp.days} {dp.days === 1 ? 'Day' : 'Days'})</h3>
            <span className="day-cost">Est. {formatCurrency(dp.dailyCost)}</span>
          </div>
          {(dp.scheduledPlaces || []).length === 0 ? (
            <p className="text-muted" style={{ padding: "14px 20px" }}>No places scheduled.</p>
          ) : (
            (dp.scheduledPlaces || []).map((sp, i) => (
              <PlaceCard key={i} place={sp} layer={sp.layer} />
            ))
          )}
        </div>
      ))}
    </div>
  );
}
