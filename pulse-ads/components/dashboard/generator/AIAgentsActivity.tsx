"use client";

import { Palette, PenTool, ShieldCheck, Layout } from "lucide-react";

interface AIAgentsActivityProps {
  progress: number;
  isGenerating: boolean;
}

const agents = [
  {
    name: "Creative Director",
    icon: Palette,
    color: "text-purple-400",
    bgColor: "bg-purple-400/10",
    borderColor: "border-purple-400/20",
    message:
      'Analyzing product geometry and brand palette. Selecting "Sunset Gold" as primary accent.',
    time: "2 mins ago",
  },
  {
    name: "Copywriter",
    icon: PenTool,
    color: "text-blue-400",
    bgColor: "bg-blue-400/10",
    borderColor: "border-blue-400/20",
    message:
      "Generating hook variations based on London weather data. Tone: Energetic & Fresh.",
    time: "Just now",
  },
  {
    name: "Brand Guardian",
    icon: ShieldCheck,
    color: "text-green-400",
    bgColor: "bg-green-400/10",
    borderColor: "border-green-400/20",
    message:
      "Logo placement verified. Safe zone checks passed. Font consistency: 100%.",
    time: "Awaiting start",
  },
  {
    name: "Layout Agent",
    icon: Layout,
    color: "text-amber-400",
    bgColor: "bg-amber-400/10",
    borderColor: "border-amber-400/20",
    message: "Rendering...",
    time: "",
    isLoading: true,
  },
];

export default function AIAgentsActivity({
  progress,
  isGenerating,
}: AIAgentsActivityProps) {
  return (
    <div className="bg-surface border border-surface-border rounded-2xl p-5 h-full flex flex-col">
      <h3 className="text-xs font-semibold uppercase tracking-wider text-primary mb-5">
        AI Agents Activity
      </h3>

      {/* Agent Cards */}
      <div className="space-y-4 flex-1 overflow-y-auto">
        {agents.map((agent, index) => (
          <div key={index} className="space-y-2">
            <div className="flex items-center gap-2">
              <div
                className={`w-6 h-6 rounded-full ${agent.bgColor} border ${agent.borderColor} flex items-center justify-center`}
              >
                <agent.icon className={`w-3 h-3 ${agent.color}`} />
              </div>
              <span className={`text-sm font-semibold ${agent.color}`}>
                {agent.name}
              </span>
            </div>
            <div className="ml-8 p-3 bg-surface-light border border-surface-border rounded-xl">
              {agent.isLoading ? (
                <div className="flex items-center gap-2">
                  <div className="flex gap-1">
                    <div
                      className="w-1.5 h-1.5 bg-amber-400 rounded-full animate-bounce"
                      style={{ animationDelay: "0ms" }}
                    />
                    <div
                      className="w-1.5 h-1.5 bg-amber-400 rounded-full animate-bounce"
                      style={{ animationDelay: "150ms" }}
                    />
                    <div
                      className="w-1.5 h-1.5 bg-amber-400 rounded-full animate-bounce"
                      style={{ animationDelay: "300ms" }}
                    />
                  </div>
                  <span className="text-xs text-muted">{agent.message}</span>
                </div>
              ) : (
                <p className="text-xs text-muted leading-relaxed">
                  {agent.message}
                </p>
              )}
            </div>
            {agent.time && (
              <p className="ml-8 text-[10px] text-muted/60">{agent.time}</p>
            )}
          </div>
        ))}
      </div>

      {/* Generation Progress */}
      <div className="mt-5 pt-4 border-t border-surface-border">
        <div className="flex items-center justify-between mb-2">
          <span className="text-sm text-muted">Generation Progress</span>
          <span className="text-sm font-bold text-primary">
            {Math.round(progress)}%
          </span>
        </div>
        <div className="w-full h-2 bg-surface-light rounded-full overflow-hidden">
          <div
            className="h-full bg-primary rounded-full transition-all duration-500 ease-out"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>
    </div>
  );
}
