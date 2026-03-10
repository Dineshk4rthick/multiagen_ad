"use client";

import { useState } from "react";
import { Image as ImageIcon, Video, RefreshCw, Download, MoreHorizontal, Heart, MessageCircle, Send } from "lucide-react";

export default function AdPreview() {
  const [activeTab, setActiveTab] = useState<"image" | "video">("image");

  return (
    <div className="bg-surface border border-surface-border rounded-2xl p-5 h-full flex flex-col">
      {/* Tabs */}
      <div className="flex items-center justify-between mb-5">
        <div className="flex gap-1 bg-surface-light rounded-xl p-1">
          <button
            onClick={() => setActiveTab("image")}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-default ${
              activeTab === "image"
                ? "bg-surface border border-surface-border text-foreground"
                : "text-muted hover:text-foreground"
            }`}
          >
            <ImageIcon className="w-4 h-4" />
            Image Ad
          </button>
          <button
            onClick={() => setActiveTab("video")}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-default ${
              activeTab === "video"
                ? "bg-surface border border-surface-border text-foreground"
                : "text-muted hover:text-foreground"
            }`}
          >
            <Video className="w-4 h-4" />
            Video Ad
          </button>
        </div>

        <div className="flex items-center gap-2">
          <button className="w-8 h-8 bg-surface-light border border-surface-border rounded-lg flex items-center justify-center text-muted hover:text-foreground transition-default">
            <RefreshCw className="w-4 h-4" />
          </button>
          <button className="w-8 h-8 bg-surface-light border border-surface-border rounded-lg flex items-center justify-center text-muted hover:text-foreground transition-default">
            <Download className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Preview Content */}
      <div className="flex-1 flex items-center justify-center">
        <div className="w-full max-w-sm">
          {/* Instagram Post Preview */}
          <div className="bg-background rounded-2xl border border-surface-border overflow-hidden">
            {/* Post Header */}
            <div className="flex items-center justify-between p-3">
              <div className="flex items-center gap-2">
                <div className="w-8 h-8 rounded-full bg-gradient-to-br from-primary/40 to-primary/20 border border-surface-border" />
                <span className="text-sm font-medium">pulse_ads_brand</span>
              </div>
              <MoreHorizontal className="w-5 h-5 text-muted" />
            </div>

            {/* Post Image */}
            <div className="aspect-square bg-gradient-to-br from-surface-light to-surface flex items-center justify-center relative">
              {/* Sneaker placeholder */}
              <div className="text-center">
                <div className="w-48 h-48 mx-auto bg-gradient-to-b from-[#d4c5a9]/20 to-[#c4b393]/10 rounded-2xl flex items-center justify-center border border-surface-border">
                  <div className="text-center">
                    <div className="text-6xl mb-2">👟</div>
                    <p className="text-xs text-muted">Product Image</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Post Actions */}
            <div className="p-3">
              <div className="flex items-center gap-4 mb-2">
                <Heart className="w-5 h-5 text-muted hover:text-red-400 cursor-pointer transition-default" />
                <MessageCircle className="w-5 h-5 text-muted hover:text-foreground cursor-pointer transition-default" />
                <Send className="w-5 h-5 text-muted hover:text-foreground cursor-pointer transition-default" />
              </div>

              {/* Caption */}
              <p className="text-sm leading-relaxed">
                <span className="font-medium">pulse_ads_brand</span>{" "}
                <span className="text-muted">
                  Beat the heat with the new ultra-breathable series. Tailored
                  for your summer hustle. 🌤️☀️
                </span>
              </p>
              <p className="text-xs text-primary/80 mt-1 uppercase tracking-wider font-medium">
                Sponsored
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
