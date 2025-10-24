// client.js
// ----------------
// Axios instance to connect React frontend to FastAPI backend

import axios from "axios";

export const api = axios.create({
  baseURL: "http://127.0.0.1:8000", // Backend URL
  headers: {
    "Content-Type": "application/json"
  }
});
