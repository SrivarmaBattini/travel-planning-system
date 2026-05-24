import axios from "axios";

const API = axios.create({ baseURL: "http://localhost:8000" });

export const getAllCities  = ()           => API.get("/admin/cities").then(r => r.data);
export const addCity       = (city)       => API.post("/admin/cities", city).then(r => r.data);
export const updateCity    = (id, data)   => API.put(`/admin/cities/${id}`, data).then(r => r.data);
export const deleteCity    = (id)         => API.delete(`/admin/cities/${id}`).then(r => r.data);

export const getPlacesByCity = (cityId)   => API.get(`/admin/cities/${cityId}/places`).then(r => r.data);
export const addPlace        = (place)    => API.post("/admin/places", place).then(r => r.data);
export const updatePlace     = (id, data) => API.put(`/admin/places/${id}`, data).then(r => r.data);
export const deletePlace     = (id)       => API.delete(`/admin/places/${id}`).then(r => r.data);
