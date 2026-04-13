import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1",
});

export function setAuthToken(token) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`;
    localStorage.setItem("ct_token", token);
  } else {
    delete api.defaults.headers.common.Authorization;
    localStorage.removeItem("ct_token");
  }
}

const existingToken = localStorage.getItem("ct_token");
if (existingToken) {
  setAuthToken(existingToken);
}

export default api;
