export function formatSources(sources?: string[]) {
  return sources?.length ? `\n\nSources: ${sources.join(", ")}` : "";
}
