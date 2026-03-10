"use client";

import { useState } from "react";
import ProductAssets from "@/components/dashboard/generator/ProductAssets";
import AdPreview from "@/components/dashboard/generator/AdPreview";
import AIAgentsActivity from "@/components/dashboard/generator/AIAgentsActivity";
import PulseSignals from "@/components/dashboard/generator/PulseSignals";

export default function GeneratorPage() {
  const [isGenerating, setIsGenerating] = useState(false);
  const [generationProgress, setGenerationProgress] = useState(72);

  const handleGenerate = () => {
    setIsGenerating(true);
    setGenerationProgress(0);
    // Simulate progress
    const interval = setInterval(() => {
      setGenerationProgress((prev) => {
        if (prev >= 100) {
          clearInterval(interval);
          setIsGenerating(false);
          return 100;
        }
        return prev + Math.random() * 8;
      });
    }, 500);
  };

  return (
    <div className="grid grid-cols-12 gap-6 h-[calc(100vh-7rem)]">
      {/* Left Panel - Product Assets & Pulse Signals */}
      <div className="col-span-3 space-y-6 overflow-y-auto pr-1">
        <ProductAssets onGenerate={handleGenerate} />
        <PulseSignals />
      </div>

      {/* Center Panel - Ad Preview */}
      <div className="col-span-6 overflow-y-auto">
        <AdPreview />
      </div>

      {/* Right Panel - AI Agents Activity */}
      <div className="col-span-3 overflow-y-auto pl-1">
        <AIAgentsActivity
          progress={Math.min(generationProgress, 100)}
          isGenerating={isGenerating}
        />
      </div>
    </div>
  );
}
