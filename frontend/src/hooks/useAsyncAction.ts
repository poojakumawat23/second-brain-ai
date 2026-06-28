import { useCallback } from "react";
import { useAppContext } from "../context/AppContext";

export function useAsyncAction() {
  const { setIsBusy, setStatus } = useAppContext();

  return useCallback(
    async (busyMessage: string, action: () => Promise<void>) => {
      setIsBusy(true);
      setStatus(busyMessage);

      try {
        await action();
      } finally {
        setIsBusy(false);
      }
    },
    [setIsBusy, setStatus]
  );
}
