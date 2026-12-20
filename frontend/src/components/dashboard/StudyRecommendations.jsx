import {
  Lightbulb,
  ArrowUpRight,
  BookOpen,
  Target,
  TrendingUp,
} from "lucide-react";

import { Link } from "react-router-dom";

export default function StudyRecommendations({
  recommendations = [],
  basePath = "/dashboard",
}) {
  const priorityStyles = {
    high: {
      label: "High Priority",
      color: "text-red-400",
      background: "bg-red-400/10",
      icon: Target,
    },
    medium: {
      label: "Medium Priority",
      color: "text-amber-400",
      background: "bg-amber-400/10",
      icon: BookOpen,
    },
    low: {
      label: "Low Priority",
      color: "text-primary",
      background: "bg-primary/10",
      icon: TrendingUp,
    },
  };

  return (
    <section className="space-y-5">
      {/* Section Header */}

      <div className="flex items-center gap-3">
        <Lightbulb
          size={28}
          className="text-primary"
        />

        <div>
          <h2 className="text-xl font-heading font-bold">
            Personalized Study Recommendations
          </h2>

          <p className="mt-2 text-sm text-muted">
            Suggested next steps based on your
            learning performance.
          </p>
        </div>
      </div>

      {/* Empty State */}

      {recommendations.length === 0 ? (
        <div className="rounded-2xl border border-border bg-surface p-6">
          <p className="text-sm text-muted">
            No recommendations available yet.
            Continue practising quizzes.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
          {recommendations.map((item, index) => {
            const style =
              priorityStyles[item.priority] ||
              priorityStyles.medium;

            const Icon = style.icon;

            const action =
              item.action === "revision"
                ? "revision"
                : "quizzes";

            return (
              <article
                key={`${item.title}-${index}`}
                className="rounded-2xl border border-border bg-surface p-6 space-y-5"
              >
                {/* Priority */}

                <div className="flex items-center justify-between gap-3">
                  <div
                    className={`w-12 h-12 rounded-xl flex items-center justify-center ${style.background} ${style.color}`}
                  >
                    <Icon size={25} />
                  </div>

                  <span
                    className={`text-xs font-semibold ${style.color}`}
                  >
                    {style.label}
                  </span>
                </div>

                {/* Recommendation Content */}

                <div>
                  <h3 className="text-lg font-heading font-semibold">
                    {item.title}
                  </h3>

                  <p className="mt-3 text-sm text-muted leading-relaxed">
                    {item.description}
                  </p>
                </div>

                {/* Action Button */}

                <Link
                  to={`${basePath}/${action}`}
                  className="flex items-center justify-center gap-2 rounded-xl border border-primary/30 py-3 text-sm font-semibold text-primary hover:bg-primary/10 transition-colors"
                >
                  {action === "revision"
                    ? "Start Revision"
                    : "Practise Quizzes"}

                  <ArrowUpRight size={18} />
                </Link>
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}