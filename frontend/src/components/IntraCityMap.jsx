import React from "react";
import { MapContainer, TileLayer, Marker, Popup, Polyline } from "react-leaflet";
import { placesToLatLngs } from "../utils/mapHelpers";
import L from "leaflet";

delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
  iconUrl:       "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
  shadowUrl:     "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
});

export default function IntraCityMap({ places, cityName }) {
  if (!places || places.length === 0) return null;

  const positions = placesToLatLngs(places);
  const center    = positions[0];

  return (
    <div className="map-container">
      <p className="text-muted mb-20" style={{ marginBottom: 8 }}>
        Route map for <strong style={{ color: "#60a5fa" }}>{cityName}</strong>
      </p>
      <MapContainer center={center} zoom={13} style={{ height: "300px", width: "100%" }}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='© OpenStreetMap contributors'
        />
        {places.map((place, i) => (
          <Marker key={i} position={[place.latitude, place.longitude]}>
            <Popup>
              <strong>{place.name}</strong><br />
              {place.arrivalTime} · ⭐ {place.rating}<br />
              {place.layer === "primary" ? "★ Primary" : "◇ Optional"}
            </Popup>
          </Marker>
        ))}
        {positions.length > 1 && (
          <Polyline positions={positions} color="#4ade80" weight={2.5} />
        )}
      </MapContainer>
    </div>
  );
}
