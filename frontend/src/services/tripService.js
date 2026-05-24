import axios from "axios";

const API = axios.create({ baseURL: "http://localhost:8000" });

export const validateTrip = (data) =>
  API.post("/trip/validate", data).then((r) => r.data);

export const filterCities = (data) =>
  API.post("/trip/filter-cities", data).then((r) => r.data);

export const generatePlans = (data) =>
  API.post("/trip/generate-plans", data).then((r) => r.data);
