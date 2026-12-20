import {
  Target,
  ArrowUpRight,
  BookOpen,
} from "lucide-react";

import { Link } from "react-router-dom";

export default function WeakTopicCard({
  topic,
  basePath,
}) {
  return (
    <article className="rounded-2xl border border-border bg-surface p-6 space-y-5">

      {/* Card Header */}

      <div className="flex items-center justify-between gap-4">

        <div className="w-12 h-12 rounded-xl bg-red-400/10 text-red-400 flex items-center justify-center">
          <Target size={25} />
        </div>

        <span className="text-2xl font-heading font-bold text-red-400">
          {topic.accuracy}%
        </span>

      </div>

      {/* Topic Information */}

      <div>

        <h3 className="text-lg font-heading font-semibold">
          {topic.topic}
        </h3>

        <p className="mt-2 text-xs text-muted">
          {topic.subject}
        </p>

      </div>

      {/* Accuracy Progress Bar */}

      <div
        className="h-2 w-full rounded-full bg-background overflow-hidden"
        role="progressbar"
        aria-label={`${topic.topic} accuracy`}
        aria-valuenow={topic.accuracy}
        aria-valuemin={0}
        aria-valuemax={100}
      >
        <div
          className="h-full rounded-full bg-red-400 transition-all duration-500"
          style={{
            width: `${Math.max(
              0,
              Math.min(100, topic.accuracy)
            )}%`,
          }}
        />
      </div>

      {/* Answer Statistics */}

      <div className="grid grid-cols-2 gap-3">

        <div className="rounded-xl bg-background p-4">

          <p className="text-xs text-muted">
            Correct
          </p>

          <p className="mt-2 text-xl font-bold text-primary">
            {topic.correct}
          </p>

        </div>

        <div className="rounded-xl bg-background p-4">

          <p className="text-xs text-muted">
            Incorrect
          </p>

          <p className="mt-2 text-xl font-bold text-red-400">
            {topic.attempted - topic.correct}
          </p>

        </div>

      </div>

      {/* Learning Recommendation */}

      <div className="flex items-start gap-2 text-sm text-muted">

        <BookOpen
          size={18}
          className="text-primary shrink-0"
        />

        Review the underlying concepts and
        practise additional questions.

      </div>

      {/* Revision Button */}

      <Link
        to={`${basePath}/revision`}
        className="flex items-center justify-center gap-2 rounded-xl border border-primary/30 text-primary py-3 text-sm font-semibold hover:bg-primary/10 transition-colors"
      >

        Open Revision

        <ArrowUpRight size={18} />

      </Link>

    </article>
  );
}