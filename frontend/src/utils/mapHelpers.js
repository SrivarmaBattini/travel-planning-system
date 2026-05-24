export const INDIA_CENTER = [20.5937, 78.9629];
export const INDIA_ZOOM  = 5;
export const CITY_ZOOM   = 12;

export const toLatLng = (obj) =>
  obj ? [obj.latitude, obj.longitude] : INDIA_CENTER;

export const placesToLatLngs = (places) =>
  places.map((p) => [p.latitude, p.longitude]);

export const citiesToLatLngs = (cities) =>
  cities.map((c) => [c.latitude, c.longitude]);
