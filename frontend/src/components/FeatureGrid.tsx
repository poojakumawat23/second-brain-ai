import { FileText, GraduationCap, Network, Tags } from "lucide-react";

const features = [
  {
    icon: FileText,
    title: "Smart summaries",
    detail: "Turn long PDFs, notes, and docs into short study-ready notes."
  },
  {
    icon: GraduationCap,
    title: "Revision tools",
    detail: "Generate flashcards, quiz prompts, and interview questions."
  },
  {
    icon: Tags,
    title: "Smart tagging",
    detail: "Organize ideas by topic without relying on folder names."
  },
  {
    icon: Network,
    title: "Knowledge graph",
    detail: "Prepare the UI for linked ideas and concept relationships."
  }
];

export function FeatureGrid() {
  return (
    <section className="feature-grid" aria-label="Second Brain AI features">
      {features.map((feature) => {
        const Icon = feature.icon;

        return (
          <article className="feature-card" key={feature.title}>
            <Icon size={20} />
            <h3>{feature.title}</h3>
            <p>{feature.detail}</p>
          </article>
        );
      })}
    </section>
  );
}
