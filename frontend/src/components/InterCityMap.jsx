import React from "react";
import { MapContainer, TileLayer, Marker, Popup, Polyline } from "react-leaflet";
import { INDIA_CENTER, INDIA_ZOOM, citiesToLatLngs } from "../utils/mapHelpers";
import L from "leaflet";

// Fix default marker icon (leaflet issue with webpack)
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
  iconUrl:       "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
  shadowUrl:     "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
});

export default function InterCityMap({ cities }) {
  if (!cities || cities.length === 0) return null;

  const positions = citiesToLatLngs(cities);
  const center    = positions[0] || INDIA_CENTER;

  return (
    <div className="map-container">
      <MapContainer center={center} zoom={6} style={{ height: "350px", width: "100%" }}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='© OpenStreetMap contributors'
        />
        {cities.map((city, i) => (
          <Marker key={i} position={[city.latitude, city.longitude]}>
            <Popup>
              <strong>{city.name}</strong><br />{city.state}
            </Popup>
          </Marker>
        ))}
        {positions.length > 1 && (
          <Polyline positions={positions} color="#2563eb" weight={3} dashArray="8,6" />
        )}
      </MapContainer>
    </div>
  );
}
