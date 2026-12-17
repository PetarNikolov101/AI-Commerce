"use client";

import { createContext, useContext, useEffect, useState, type ReactNode } from "react";

type Ctx = {
  user: string | null;
  login: (email: string) => void;
  logout: () => void;
  loginOpen: boolean;
  openLogin: () => void;
  closeLogin: () => void;
};
const AuthContext = createContext<Ctx | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<string | null>(null);
  const [loginOpen, setLoginOpen] = useState(false);

  useEffect(() => {
    try {
      const saved = localStorage.getItem("demo_user");
      if (saved) setUser(saved);
    } catch {}
  }, []);

  const login = (email: string) => {
    setUser(email);
    setLoginOpen(false);
    try {
      localStorage.setItem("demo_user", email);
    } catch {}
  };

  const logout = () => {
    setUser(null);
    try {
      localStorage.removeItem("demo_user");
    } catch {}
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        login,
        logout,
        loginOpen,
        openLogin: () => setLoginOpen(true),
        closeLogin: () => setLoginOpen(false),
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
}