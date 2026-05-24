import React from "react";
import { formatCurrency, formatRating, formatDuration, capitalize } from "../utils/formatters";

export default function PlaceCard({ place, layer }) {
  return (
    <div className="place-row">
      <div className="place-time">{place.arrivalTime || "—"}</div>
      <div className="place-info">
        <div className="place-name">{place.name}</div>
        <div className="place-cat">{capitalize(place.category)} · {formatDuration(place.visitDurationHrs)} · Best: {place.bestTimeOfDay}</div>
        <div className={layer === "primary" ? "place-layer-primary" : "place-layer-optional"}>
          {layer === "primary" ? "★ Primary Interest" : "◇ Optional Suggestion"}
        </div>
      </div>
      <div>
        <div className="place-rating">{formatRating(place.rating)}</div>
        <div className="place-cost">{place.entryCost === 0 ? "Free" : formatCurrency(place.entryCost)}</div>
      </div>
    </div>
  );
}
