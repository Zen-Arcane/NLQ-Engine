import type { RegisterPayload,LoginPayload } from "@/types/auth";
import api from "@/config/api"

export const registerUser = (data: RegisterPayload) =>
  api.post("/user/register", data);

export const loginUser = (data: LoginPayload) =>
  api.post("/auth/login", data);

export const logout = () =>
  api.post("/auth/logout");

