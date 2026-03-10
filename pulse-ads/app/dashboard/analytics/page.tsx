import { BarChart3, TrendingUp, Eye, MousePointerClick, DollarSign } from "lucide-react";

const metrics = [
  { label: "Total Reach", value: "1.2M", change: "+18.3%", icon: Eye },
  { label: "Engagement Rate", value: "6.4%", change: "+2.8%", icon: MousePointerClick },
  { label: "Conversion Rate", value: "3.2%", change: "+1.5%", icon: TrendingUp },
  { label: "Ad Spend ROI", value: "4.7x", change: "+0.8x", icon: DollarSign },
];

const weeklyData = [
  { day: "Mon", value: 65 },
  { day: "Tue", value: 78 },
  { day: "Wed", value: 52 },
  { day: "Thu", value: 91 },
  { day: "Fri", value: 85 },
  { day: "Sat", value: 42 },
  { day: "Sun", value: 70 },
];

export default function AnalyticsPage() {
  const maxValue = Math.max(...weeklyData.map((d) => d.value));

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold">Analytics</h2>
        <p className="text-sm text-muted mt-1">
          Track performance across all your campaigns
        </p>
      </div>

      {/* Metrics */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {metrics.map((metric, i) => (
          <div
            key={i}
            className="p-5 bg-surface border border-surface-border rounded-2xl card-hover"
          >
            <div className="flex items-center justify-between mb-4">
              <div className="w-10 h-10 bg-surface-light border border-surface-border rounded-xl flex items-center justify-center">
                <metric.icon className="w-4.5 h-4.5 text-primary" />
              </div>
              <span className="text-xs font-medium px-2 py-1 rounded-full text-green-400 bg-green-400/10">
                {metric.change}
              </span>
            </div>
            <p className="text-2xl font-bold">{metric.value}</p>
            <p className="text-xs text-muted mt-1">{metric.label}</p>
          </div>
        ))}
      </div>

      {/* Chart Placeholder */}
      <div className="bg-surface border border-surface-border rounded-2xl p-6">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-2">
            <BarChart3 className="w-5 h-5 text-primary" />
            <h3 className="font-semibold">Weekly Performance</h3>
          </div>
          <select className="bg-surface-light border border-surface-border rounded-lg px-3 py-1.5 text-sm text-muted focus:outline-none">
            <option>This Week</option>
            <option>Last Week</option>
            <option>Last Month</option>
          </select>
        </div>

        {/* Simple Bar Chart */}
        <div className="flex items-end justify-between gap-3 h-48">
          {weeklyData.map((item, i) => (
            <div key={i} className="flex-1 flex flex-col items-center gap-2">
              <div className="w-full relative flex-1 flex items-end">
                <div
                  className="w-full bg-primary/20 hover:bg-primary/30 rounded-t-lg transition-default"
                  style={{ height: `${(item.value / maxValue) * 100}%` }}
                >
                  <div
                    className="absolute bottom-0 w-full bg-primary rounded-t-lg transition-all duration-500"
                    style={{ height: `${(item.value / maxValue) * 60}%` }}
                  />
                </div>
              </div>
              <span className="text-xs text-muted">{item.day}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
