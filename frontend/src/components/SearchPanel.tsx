import { Search } from "lucide-react";
import { useState } from "react";
import { useAppContext } from "../context/AppContext";
import { useAsyncAction } from "../hooks/useAsyncAction";
import { searchKnowledgeBase } from "../services/api";
import { formatSearchResults } from "../utils/formatters";

type SearchPanelProps = {
  onResults: (content: string) => void;
};

export function SearchPanel({ onResults }: SearchPanelProps) {
  const [query, setQuery] = useState("");
  const { isBusy, setStatus } = useAppContext();
  const runAction = useAsyncAction();

  async function submitSearch() {
    if (!query.trim()) {
      setStatus("Please enter a search query.");
      return;
    }

    await runAction("Searching by meaning...", async () => {
      try {
        const data = await searchKnowledgeBase(query);
        onResults(formatSearchResults(data.results));
        setStatus("Search complete.");
      } catch {
        setStatus("Could not reach the search endpoint yet.");
      }
    });
  }

  return (
    <section className="surface">
      <div className="section-title">
        <Search size={20} />
        <h3>Semantic Search</h3>
      </div>
      <input
        value={query}
        onChange={(event) => setQuery(event.target.value)}
        placeholder="Search your notes by meaning"
      />
      <button className="secondary-button" disabled={isBusy} onClick={submitSearch}>
        <Search size={17} />
        Search
      </button>
    </section>
  );
}
