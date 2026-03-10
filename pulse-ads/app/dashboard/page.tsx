import { Wand2, TrendingUp, Eye, MousePointerClick } from "lucide-react";
import Link from "next/link";

const stats = [
  {
    label: "Ads Generated",
    value: "1,247",
    change: "+12.5%",
    icon: Wand2,
    positive: true,
  },
  {
    label: "Total Impressions",
    value: "482K",
    change: "+8.2%",
    icon: Eye,
    positive: true,
  },
  {
    label: "Click Rate",
    value: "4.8%",
    change: "+2.1%",
    icon: MousePointerClick,
    positive: true,
  },
  {
    label: "Conversions",
    value: "3,892",
    change: "+15.3%",
    icon: TrendingUp,
    positive: true,
  },
];

const recentAds = [
  {
    name: "Summer Collection - Instagram",
    status: "Active",
    impressions: "12.4K",
    ctr: "5.2%",
    date: "2 hours ago",
  },
  {
    name: "Product Launch - LinkedIn",
    status: "Active",
    impressions: "8.1K",
    ctr: "3.8%",
    date: "5 hours ago",
  },
  {
    name: "Flash Sale - Stories",
    status: "Paused",
    impressions: "24.7K",
    ctr: "6.1%",
    date: "1 day ago",
  },
  {
    name: "Brand Awareness - Feed",
    status: "Completed",
    impressions: "45.2K",
    ctr: "4.5%",
    date: "3 days ago",
  },
];

export default function DashboardPage() {
  return (
    <div className="space-y-6">
      {/* Welcome */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold">Welcome back, Alex</h2>
          <p className="text-sm text-muted mt-1">
            Here&apos;s what&apos;s happening with your ads today.
          </p>
        </div>
        <Link
          href="/dashboard/generator"
          className="inline-flex items-center gap-2 px-5 py-2.5 bg-primary text-background font-medium text-sm rounded-full hover:bg-primary-hover transition-default"
        >
          <Wand2 className="w-4 h-4" />
          Generate New Ad
        </Link>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {stats.map((stat, i) => (
          <div
            key={i}
            className="p-5 bg-surface border border-surface-border rounded-2xl card-hover"
          >
            <div className="flex items-center justify-between mb-4">
              <div className="w-10 h-10 bg-surface-light border border-surface-border rounded-xl flex items-center justify-center">
                <stat.icon className="w-4.5 h-4.5 text-primary" />
              </div>
              <span
                className={`text-xs font-medium px-2 py-1 rounded-full ${
                  stat.positive
                    ? "text-green-400 bg-green-400/10"
                    : "text-red-400 bg-red-400/10"
                }`}
              >
                {stat.change}
              </span>
            </div>
            <p className="text-2xl font-bold">{stat.value}</p>
            <p className="text-xs text-muted mt-1">{stat.label}</p>
          </div>
        ))}
      </div>

      {/* Recent Ads Table */}
      <div className="bg-surface border border-surface-border rounded-2xl overflow-hidden">
        <div className="px-6 py-4 border-b border-surface-border flex items-center justify-between">
          <h3 className="font-semibold">Recent Ads</h3>
          <Link
            href="/dashboard/campaigns"
            className="text-xs text-muted hover:text-primary transition-default"
          >
            View All →
          </Link>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-surface-border">
                <th className="text-left px-6 py-3 text-xs font-medium text-muted uppercase tracking-wider">
                  Ad Name
                </th>
                <th className="text-left px-6 py-3 text-xs font-medium text-muted uppercase tracking-wider">
                  Status
                </th>
                <th className="text-left px-6 py-3 text-xs font-medium text-muted uppercase tracking-wider">
                  Impressions
                </th>
                <th className="text-left px-6 py-3 text-xs font-medium text-muted uppercase tracking-wider">
                  CTR
                </th>
                <th className="text-left px-6 py-3 text-xs font-medium text-muted uppercase tracking-wider">
                  Created
                </th>
              </tr>
            </thead>
            <tbody>
              {recentAds.map((ad, i) => (
                <tr
                  key={i}
                  className="border-b border-surface-border/50 last:border-0 hover:bg-surface-light/50 transition-default"
                >
                  <td className="px-6 py-4 text-sm font-medium">{ad.name}</td>
                  <td className="px-6 py-4">
                    <span
                      className={`text-xs font-medium px-2.5 py-1 rounded-full ${
                        ad.status === "Active"
                          ? "text-green-400 bg-green-400/10"
                          : ad.status === "Paused"
                          ? "text-yellow-400 bg-yellow-400/10"
                          : "text-muted bg-surface-light"
                      }`}
                    >
                      {ad.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-sm text-muted">
                    {ad.impressions}
                  </td>
                  <td className="px-6 py-4 text-sm text-muted">{ad.ctr}</td>
                  <td className="px-6 py-4 text-sm text-muted">{ad.date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
