import { createContext, useContext, useMemo, useState, type ReactNode } from "react";

type AppContextValue = {
  status: string;
  isBusy: boolean;
  setStatus: (status: string) => void;
  setIsBusy: (isBusy: boolean) => void;
};

const AppContext = createContext<AppContextValue | undefined>(undefined);

export function AppProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState("Ready");
  const [isBusy, setIsBusy] = useState(false);

  const value = useMemo(
    () => ({
      status,
      isBusy,
      setStatus,
      setIsBusy
    }),
    [status, isBusy]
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
