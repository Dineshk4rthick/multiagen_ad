import { Upload, Bot, Video, ArrowRight } from "lucide-react";

const features = [
  {
    icon: Upload,
    title: "Upload Product Image",
    description:
      "Simply drag and drop your product assets. Our AI vision agents analyze features, lighting, and context automatically.",
  },
  {
    icon: Bot,
    title: "AI Ad Generation",
    description:
      "Generate high-converting copy and layouts tailored to your target audience's psychological profile in real-time.",
  },
  {
    icon: Video,
    title: "Auto Video Ad Creation",
    description:
      "Transform static images into professional 15-second motion graphics and video ads designed for social performance.",
  },
];

export default function Features() {
  return (
    <section id="features" className="py-24 relative">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center mb-16 space-y-4">
          <p className="text-xs uppercase tracking-[0.25em] text-primary font-medium">
            The Engine
          </p>
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold">
            Transform Your Marketing
            <br />
            Strategy with AI
          </h2>
        </div>

        {/* Feature Cards */}
        <div className="grid md:grid-cols-3 gap-6 stagger-children">
          {features.map((feature, index) => (
            <div
              key={index}
              className="group p-8 bg-surface border border-surface-border rounded-2xl card-hover"
            >
              {/* Icon */}
              <div className="w-12 h-12 bg-surface-light border border-surface-border rounded-xl flex items-center justify-center mb-6">
                <feature.icon className="w-5 h-5 text-primary" />
              </div>

              {/* Content */}
              <h3 className="text-lg font-semibold mb-3">{feature.title}</h3>
              <p className="text-sm text-muted leading-relaxed mb-6">
                {feature.description}
              </p>

              {/* Learn more link */}
              <a
                href="#"
                className="inline-flex items-center gap-1.5 text-sm text-muted hover:text-foreground transition-default group-hover:text-primary"
              >
                Learn more
                <ArrowRight className="w-3.5 h-3.5 group-hover:translate-x-1 transition-transform" />
              </a>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
