import axios from "axios";

const API = axios.create({ baseURL: "http://localhost:8000" });

export const selectPlan = (data) =>
  API.post("/plan/select", data).then((r) => r.data);
