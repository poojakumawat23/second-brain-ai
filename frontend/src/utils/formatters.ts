import type { SearchResult } from "../services/api";

export function formatSources(sources?: string[]) {
  return sources?.length ? `\n\nSources: ${sources.join(", ")}` : "";
}

export function formatSearchResults(results?: SearchResult[]) {
  if (!results?.length) {
    return "No matching knowledge chunks were returned.";
  }

  return results
    .map((result, index) => {
      const source = result.source ?? "Unknown source";
      const content = result.content ?? "No preview returned.";

      return `${index + 1}. ${source}\n${content}`;
    })
    .join("\n\n");
}
