import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";

export type AppTheme = "light" | "dark";
export type AppLanguage = "English" | "Hindi" | "Telugu";

type AppContextValue = {
  status: string;
  isBusy: boolean;
  theme: AppTheme;
  language: AppLanguage;
  setStatus: (status: string) => void;
  setIsBusy: (isBusy: boolean) => void;
  setTheme: (theme: AppTheme) => void;
  setLanguage: (language: AppLanguage) => void;
};

const AppContext = createContext<AppContextValue | undefined>(undefined);

export function AppProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState("Ready");
  const [isBusy, setIsBusy] = useState(false);
  const [theme, setTheme] = useState<AppTheme>("light");
  const [language, setLanguage] = useState<AppLanguage>("English");

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
  }, [theme]);

  const value = useMemo(
    () => ({
      status,
      isBusy,
      theme,
      language,
      setStatus,
      setIsBusy,
      setTheme,
      setLanguage
    }),
    [status, isBusy, theme, language]
  );
  

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

export function useAppContext() {
  const context = useContext(AppContext);

  if (!context) {
    throw new Error("useAppContext must be used inside AppProvider");
  }

  return context;
}
