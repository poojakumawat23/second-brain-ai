import { BarChart3, FileText, MessageSquareText, Search } from "lucide-react";
import { dashboardStats } from "../utils/dashboardData";

const icons = [FileText, Search, MessageSquareText, BarChart3];

export function StatsPanel() {
  return (
    <section className="stats-grid" aria-label="Dashboard overview">
      {dashboardStats.map((stat, index) => {
        const Icon = icons[index] ?? BarChart3;

        return (
          <article className="stat-card" key={stat.label}>
            <Icon size={20} aria-hidden="true" />
            <span>{stat.label}</span>
            <strong>{stat.value}</strong>
            <small>{stat.detail}</small>
          </article>
        );
      })}
    </section>
  );
}
