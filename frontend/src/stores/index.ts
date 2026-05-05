import { create } from "zustand";

interface AuthState {
  token: string | null;
  isAuthenticated: boolean;
  login: (token: string) => void;
  logout: () => void;
  initialize: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  token: null,
  isAuthenticated: false,
  login: (token: string) => {
    localStorage.setItem("access_token", token);
    set({ token, isAuthenticated: true });
  },
  logout: () => {
    localStorage.removeItem("access_token");
    set({ token: null, isAuthenticated: false });
  },
  initialize: () => {
    const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
    set({ token, isAuthenticated: !!token });
  },
}));

interface AppState {
  selectedProjectId: string | null;
  selectedModelId: string;
  sidebarOpen: boolean;
  setSelectedProjectId: (id: string | null) => void;
  setSelectedModelId: (id: string) => void;
  toggleSidebar: () => void;
  setSidebarOpen: (open: boolean) => void;
}

export const useAppStore = create<AppState>((set) => ({
  selectedProjectId: null,
  selectedModelId: "openai/gpt-4o",
  sidebarOpen: true,
  setSelectedProjectId: (id) => set({ selectedProjectId: id }),
  setSelectedModelId: (id) => set({ selectedModelId: id }),
  toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
  setSidebarOpen: (open) => set({ sidebarOpen: open }),
}));
