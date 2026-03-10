import Link from "next/link";
import { ArrowRight, Users } from "lucide-react";

export default function Hero() {
  return (
    <section className="relative min-h-screen flex items-center pt-16">
      {/* Background gradient effects */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-primary/5 rounded-full blur-3xl" />
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-primary/3 rounded-full blur-3xl" />
      </div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Left Content */}
          <div className="space-y-8">
            {/* Badge */}
            <div className="inline-flex items-center gap-2 px-3 py-1.5 bg-surface border border-surface-border rounded-full">
              <span className="w-2 h-2 bg-primary rounded-full animate-pulse-dot" />
              <span className="text-xs text-muted uppercase tracking-wider font-medium">
                V2.0 Now Live
              </span>
            </div>

            {/* Headline */}
            <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold leading-[1.1] tracking-tight">
              AI That Creates
              <br />
              Ads That{" "}
              <span className="gradient-text">Adapt</span>
              <br />
              to the World
            </h1>

            {/* Subheadline */}
            <p className="text-lg text-muted max-w-md leading-relaxed">
              Upload your product and let AI agents generate dynamic
              advertisements in seconds. High-converting layouts tailored to
              your brand identity.
            </p>

            {/* CTAs */}
            <div className="flex flex-wrap items-center gap-4">
              <Link
                href="/dashboard"
                className="group inline-flex items-center gap-2 px-6 py-3 bg-primary text-background font-medium rounded-full hover:bg-primary-hover transition-default"
              >
                Get Started for Free
                <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
              </Link>
              <Link
                href="#"
                className="inline-flex items-center gap-2 px-6 py-3 bg-surface border border-surface-border text-foreground font-medium rounded-full hover:border-muted transition-default"
              >
                View Demo
              </Link>
            </div>

            {/* Social proof */}
            <div className="flex items-center gap-3 pt-2">
              <div className="flex -space-x-2">
                {[1, 2, 3].map((i) => (
                  <div
                    key={i}
                    className="w-8 h-8 rounded-full bg-surface-light border-2 border-background flex items-center justify-center"
                  >
                    <Users className="w-3.5 h-3.5 text-muted" />
                  </div>
                ))}
              </div>
              <p className="text-sm text-muted">
                Trusted by{" "}
                <span className="text-foreground font-medium">2,500+</span>{" "}
                marketing agencies
              </p>
            </div>
          </div>

          {/* Right Side - Product Preview */}
          <div className="relative">
            <div className="relative bg-surface rounded-2xl border border-surface-border overflow-hidden p-1">
              {/* AI Enhancing badge */}
              <div className="absolute top-4 right-4 z-10 inline-flex items-center gap-1.5 px-3 py-1.5 bg-surface/90 backdrop-blur-sm border border-surface-border rounded-full">
                <svg
                  className="w-3.5 h-3.5 text-primary"
                  viewBox="0 0 24 24"
                  fill="currentColor"
                >
                  <path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z" />
                </svg>
                <span className="text-xs font-medium text-foreground">
                  AI ENHANCING...
                </span>
              </div>

              {/* Preview Image placeholder */}
              <div className="aspect-[4/3] bg-gradient-to-br from-surface-light to-surface rounded-xl flex items-center justify-center">
                <div className="text-center space-y-4">
                  <div className="w-32 h-44 mx-auto bg-gradient-to-b from-purple-900/30 to-purple-800/10 rounded-xl border border-purple-500/20 flex items-center justify-center">
                    <div className="text-center">
                      <div className="text-2xl font-bold text-purple-300/80">
                        Product
                      </div>
                      <div className="text-xs text-purple-400/60 mt-1">
                        Preview
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Progress bar at bottom */}
              <div className="flex gap-1 p-3">
                <div className="h-1.5 flex-1 bg-primary rounded-full" />
                <div className="h-1.5 flex-[0.6] bg-primary/40 rounded-full" />
                <div className="h-1.5 flex-[0.3] bg-surface-light rounded-full" />
              </div>
            </div>

            {/* Floating decorative element */}
            <div className="absolute -bottom-4 -right-4 w-20 h-20 bg-primary/10 rounded-full blur-2xl" />
          </div>
        </div>
      </div>
    </section>
  );
}
