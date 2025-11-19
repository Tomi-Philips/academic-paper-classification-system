import axios from "axios";
import { auth } from "../config/firebase";

// Create axios instance with base configuration
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000",
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});

// Request interceptor to add authentication token
api.interceptors.request.use(
  async (config) => {
    try {
      const user = auth.currentUser;
      if (user) {
        const token = await user.getIdToken();
        config.headers.Authorization = `Bearer ${token}`;
      }
    } catch (error) {
      console.error("Error getting auth token:", error);
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      console.error("Unauthorized access - redirecting to login");
      // You can dispatch a logout action here if using Redux
    }
    return Promise.reject(error);
  }
);

// API endpoints
export const apiService = {
  // Health check
  healthCheck: () => api.get("/api/health"),

  // Root endpoint
  getRoot: () => api.get("/"),

  // Prediction endpoints
  predictFromText: (data) => api.post("/api/predict", data),

  predictFromFile: (file) => {
    const formData = new FormData();
    formData.append("file", file);
    return api.post("/api/predict", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
  },

  // Feedback endpoint
  submitFeedback: (data) => api.post("/api/feedback", data),

  // History endpoint
  getUserHistory: (limit = 50) => api.get(`/api/history?limit=${limit}`),

  // Labels endpoint
  getSupportedLabels: () => api.get("/api/labels"),

  // Test endpoint (for development)
  testConnection: async () => {
    try {
      const response = await api.get("/");
      return { success: true, data: response.data };
    } catch (error) {
      return { success: false, error: error.message };
    }
  },
};

export default api;
