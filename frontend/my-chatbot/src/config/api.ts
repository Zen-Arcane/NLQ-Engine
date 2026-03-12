import axios from "axios";
import type { AxiosInstance } from "axios";
import { ENV } from "./env";

const api: AxiosInstance = axios.create({
  baseURL: ENV.API_URL,
  withCredentials: true,
  headers: {
    "Content-Type": "application/json",
  },
});

export default api;