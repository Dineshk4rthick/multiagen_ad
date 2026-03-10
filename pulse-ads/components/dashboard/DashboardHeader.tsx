"use client";

import { Bell, Settings, Coins } from "lucide-react";

export default function DashboardHeader() {
  return (
    <header className="h-16 border-b border-surface-border bg-background/80 backdrop-blur-xl flex items-center justify-between px-6">
      <div className="flex items-center gap-3">
        <h1 className="text-lg font-semibold text-foreground">Ad Generator</h1>
        <span className="px-2 py-0.5 bg-surface border border-surface-border rounded-md text-[10px] font-medium text-muted uppercase tracking-wider">
          V2.4 Beta
        </span>
      </div>

      <div className="flex items-center gap-4">
        {/* Credits */}
        <div className="flex items-center gap-2 px-3 py-1.5 bg-surface border border-surface-border rounded-full">
          <Coins className="w-4 h-4 text-primary" />
          <span className="text-sm font-medium text-foreground">
            2,450 Credits
          </span>
        </div>

        {/* Notifications */}
        <button className="relative w-9 h-9 bg-surface border border-surface-border rounded-full flex items-center justify-center text-muted hover:text-foreground transition-default">
          <Bell className="w-4 h-4" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-primary rounded-full" />
        </button>

        {/* Settings */}
        <button className="w-9 h-9 bg-surface border border-surface-border rounded-full flex items-center justify-center text-muted hover:text-foreground transition-default">
          <Settings className="w-4 h-4" />
        </button>
      </div>
    </header>
  );
}
