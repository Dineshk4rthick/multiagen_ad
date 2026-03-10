import { Sun, TrendingUp, Clock } from "lucide-react";

const signals = [
  {
    icon: Sun,
    color: "text-orange-400",
    title: "Heatwave Alert",
    detail: "London: 32°C • High demand for coolants",
  },
  {
    icon: TrendingUp,
    color: "text-pink-400",
    title: "Macro Trend",
    detail: "#SummerVibes trending (+240%)",
  },
  {
    icon: Clock,
    color: "text-yellow-400",
    title: "Peak Hour",
    detail: "Optimal posting in 45 mins",
  },
];

export default function PulseSignals() {
  return (
    <div className="bg-surface border border-surface-border rounded-2xl p-5">
      <div className="flex items-center justify-between mb-5">
        <h3 className="text-xs font-semibold uppercase tracking-wider text-primary">
          Pulse Signals
        </h3>
        <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse-dot" />
      </div>

      <div className="space-y-3">
        {signals.map((signal, index) => (
          <div
            key={index}
            className="flex items-start gap-3 p-3 bg-surface-light border border-surface-border rounded-xl"
          >
            <signal.icon className={`w-4 h-4 ${signal.color} mt-0.5 shrink-0`} />
            <div>
              <p className="text-sm font-medium">{signal.title}</p>
              <p className="text-xs text-muted mt-0.5">{signal.detail}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
