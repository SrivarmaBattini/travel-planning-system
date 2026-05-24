/**
 * Helper functions for building Leaflet map data
 * from place and city objects.
 */
export function useMap() {
  const buildMarkers = (places) =>
    places.map((p) => ({
      position: [p.latitude, p.longitude],
      label:    p.name || p.cityName,
      popup:    `${p.name} — ⭐ ${p.rating || ""}`,
    }));

  const buildCityMarkers = (cities) =>
    cities.map((c) => ({
      position: [c.latitude, c.longitude],
      label:    c.name,
      popup:    `${c.name}, ${c.state}`,
    }));

  const buildPolyline = (places) =>
    places.map((p) => [p.latitude, p.longitude]);

  return { buildMarkers, buildCityMarkers, buildPolyline };
}
