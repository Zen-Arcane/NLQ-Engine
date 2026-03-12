import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";
import api from "@/config/api";


type ProtectedRouteProps = {
  children: React.ReactNode;
};

export default function ProtectedRoute({ children }: ProtectedRouteProps) {
  const [loading, setLoading] = useState(true);
  const [isAuth, setIsAuth] = useState(false); 

  useEffect(() => {
    const checkAuth = async () => {
      try {
        await api.get("/auth/me"); // cookie auto sent
        setIsAuth(true);
      } catch {
        setIsAuth(false);
      } finally {
        setLoading(false);
      }
    };

    checkAuth();
  }, []);

  if (loading) return <div>Loading...</div>;

  if (!isAuth) {
    return <Navigate to="/" replace />;
  }

  return <>{children}</>;
}