"use client";

import { useState } from "react";
import {
  Upload,
  ChevronDown,
  Sparkles,
  Instagram,
  Linkedin,
} from "lucide-react";

interface ProductAssetsProps {
  onGenerate: () => void;
}

export default function ProductAssets({ onGenerate }: ProductAssetsProps) {
  const [category, setCategory] = useState("Food & Beverage");
  const [campaignGoal, setCampaignGoal] = useState("");
  const [selectedPlatforms, setSelectedPlatforms] = useState<string[]>([
    "Instagram",
  ]);

  const togglePlatform = (platform: string) => {
    setSelectedPlatforms((prev) =>
      prev.includes(platform)
        ? prev.filter((p) => p !== platform)
        : [...prev, platform]
    );
  };

  return (
    <div className="bg-surface border border-surface-border rounded-2xl p-5">
      <h3 className="text-xs font-semibold uppercase tracking-wider text-primary mb-5">
        Product Assets
      </h3>

      {/* Upload Area */}
      <div className="border-2 border-dashed border-surface-border rounded-xl p-8 text-center hover:border-primary/30 transition-default cursor-pointer mb-5">
        <Upload className="w-8 h-8 text-muted mx-auto mb-3" />
        <p className="text-sm text-muted">
          Drag & drop product images or{" "}
          <span className="text-primary underline">browse</span>
        </p>
      </div>

      {/* Category Dropdown */}
      <div className="mb-4">
        <label className="text-xs text-muted block mb-2">Category</label>
        <div className="relative">
          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="w-full appearance-none bg-surface-light border border-surface-border rounded-xl px-4 py-2.5 text-sm text-foreground focus:outline-none focus:border-primary/50 transition-default"
          >
            <option>Food & Beverage</option>
            <option>Fashion & Apparel</option>
            <option>Technology</option>
            <option>Health & Beauty</option>
            <option>Home & Living</option>
            <option>Sports & Fitness</option>
          </select>
          <ChevronDown className="absolute right-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted pointer-events-none" />
        </div>
      </div>

      {/* Campaign Goal */}
      <div className="mb-4">
        <label className="text-xs text-muted block mb-2">Campaign Goal</label>
        <input
          type="text"
          value={campaignGoal}
          onChange={(e) => setCampaignGoal(e.target.value)}
          placeholder="e.g. Increase summer sales"
          className="w-full bg-surface-light border border-surface-border rounded-xl px-4 py-2.5 text-sm text-foreground placeholder:text-muted/50 focus:outline-none focus:border-primary/50 transition-default"
        />
      </div>

      {/* Platforms */}
      <div className="mb-6">
        <label className="text-xs text-muted block mb-2">Platforms</label>
        <div className="flex gap-2">
          <button
            onClick={() => togglePlatform("Instagram")}
            className={`flex items-center gap-2 px-4 py-2 rounded-xl text-sm font-medium transition-default ${
              selectedPlatforms.includes("Instagram")
                ? "bg-primary text-background"
                : "bg-surface-light border border-surface-border text-muted hover:text-foreground"
            }`}
          >
            <Instagram className="w-4 h-4" />
            Instagram
          </button>
          <button
            onClick={() => togglePlatform("LinkedIn")}
            className={`flex items-center gap-2 px-4 py-2 rounded-xl text-sm font-medium transition-default ${
              selectedPlatforms.includes("LinkedIn")
                ? "bg-primary text-background"
                : "bg-surface-light border border-surface-border text-muted hover:text-foreground"
            }`}
          >
            <Linkedin className="w-4 h-4" />
            LinkedIn
          </button>
        </div>
      </div>

      {/* Generate Button */}
      <button
        onClick={onGenerate}
        className="w-full flex items-center justify-center gap-2 px-4 py-3 bg-primary text-background font-semibold text-sm rounded-xl hover:bg-primary-hover transition-default glow-primary uppercase tracking-wider"
      >
        <Sparkles className="w-4 h-4" />
        Generate Ad
      </button>
    </div>
  );
}
