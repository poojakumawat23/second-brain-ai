type ResultPanelProps = {
  content: string;
};

export function ResultPanel({ content }: ResultPanelProps) {
  return (
    <section className="result-panel" aria-live="polite">
      <pre>{content}</pre>
    </section>
  );
}
