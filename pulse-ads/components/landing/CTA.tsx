import Link from "next/link";

export default function CTA() {
  return (
    <section className="py-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="relative overflow-hidden rounded-3xl bg-surface border border-surface-border">
          {/* Background glow */}
          <div className="absolute inset-0">
            <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[600px] h-[300px] bg-primary/8 rounded-full blur-3xl" />
          </div>

          <div className="relative px-8 py-20 text-center">
            <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold mb-4">
              Ready to scale your
              <br />
              <span className="gradient-text">advertising?</span>
            </h2>
            <p className="text-muted text-base max-w-md mx-auto mb-8">
              Join the future of dynamic ad creation today. Start your 7-day
              free trial with unlimited generation.
            </p>
            <Link
              href="/dashboard"
              className="inline-flex items-center px-8 py-3.5 bg-primary text-background font-medium rounded-full hover:bg-primary-hover transition-default glow-primary"
            >
              Get Started for Free
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
