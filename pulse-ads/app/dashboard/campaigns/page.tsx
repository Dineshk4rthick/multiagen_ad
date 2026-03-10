import { Megaphone, Plus, MoreHorizontal } from "lucide-react";

const campaigns = [
  {
    name: "Summer Collection 2024",
    status: "Active",
    ads: 12,
    spend: "$2,450",
    impressions: "145K",
    conversions: 342,
  },
  {
    name: "Product Launch - Q3",
    status: "Active",
    ads: 8,
    spend: "$1,820",
    impressions: "98K",
    conversions: 215,
  },
  {
    name: "Brand Awareness",
    status: "Paused",
    ads: 5,
    spend: "$890",
    impressions: "67K",
    conversions: 128,
  },
  {
    name: "Holiday Sale Preview",
    status: "Draft",
    ads: 3,
    spend: "$0",
    impressions: "—",
    conversions: 0,
  },
  {
    name: "Retargeting - Website Visitors",
    status: "Active",
    ads: 6,
    spend: "$1,200",
    impressions: "82K",
    conversions: 198,
  },
];

export default function CampaignsPage() {
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold">Campaigns</h2>
          <p className="text-sm text-muted mt-1">
            Manage and monitor all your advertising campaigns
          </p>
        </div>
        <button className="inline-flex items-center gap-2 px-5 py-2.5 bg-primary text-background font-medium text-sm rounded-full hover:bg-primary-hover transition-default">
          <Plus className="w-4 h-4" />
          New Campaign
        </button>
      </div>

      {/* Campaign Cards */}
      <div className="grid gap-4">
        {campaigns.map((campaign, i) => (
          <div
            key={i}
            className="bg-surface border border-surface-border rounded-2xl p-5 card-hover"
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-4">
                <div className="w-10 h-10 bg-surface-light border border-surface-border rounded-xl flex items-center justify-center">
                  <Megaphone className="w-4.5 h-4.5 text-primary" />
                </div>
                <div>
                  <h3 className="font-medium">{campaign.name}</h3>
                  <p className="text-xs text-muted mt-0.5">
                    {campaign.ads} ads • {campaign.spend} spent
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-4">
                <span
                  className={`text-xs font-medium px-2.5 py-1 rounded-full ${
                    campaign.status === "Active"
                      ? "text-green-400 bg-green-400/10"
                      : campaign.status === "Paused"
                      ? "text-yellow-400 bg-yellow-400/10"
                      : "text-muted bg-surface-light"
                  }`}
                >
                  {campaign.status}
                </span>
                <div className="text-right">
                  <p className="text-sm font-medium">
                    {campaign.impressions}
                  </p>
                  <p className="text-xs text-muted">impressions</p>
                </div>
                <div className="text-right">
                  <p className="text-sm font-medium">
                    {campaign.conversions}
                  </p>
                  <p className="text-xs text-muted">conversions</p>
                </div>
                <button className="w-8 h-8 bg-surface-light border border-surface-border rounded-lg flex items-center justify-center text-muted hover:text-foreground transition-default">
                  <MoreHorizontal className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
