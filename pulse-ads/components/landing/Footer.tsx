import Link from "next/link";
import { Zap } from "lucide-react";

const footerLinks = {
  Product: [
    { label: "Features", href: "#features" },
    { label: "Integrations", href: "#" },
    { label: "Pricing", href: "#pricing" },
  ],
  Resources: [
    { label: "Docs", href: "#" },
    { label: "Blog", href: "#" },
    { label: "API Reference", href: "#" },
  ],
  Company: [
    { label: "About Us", href: "#" },
    { label: "Careers", href: "#" },
    { label: "Legal", href: "#" },
  ],
  Support: [
    { label: "Contact", href: "#" },
    { label: "GitHub", href: "#" },
    { label: "Twitter", href: "#" },
  ],
};

export default function Footer() {
  return (
    <footer className="border-t border-surface-border bg-background">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="grid grid-cols-2 md:grid-cols-6 gap-8">
          {/* Brand */}
          <div className="col-span-2 space-y-4">
            <Link href="/" className="flex items-center gap-2">
              <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
                <Zap className="w-5 h-5 text-background" fill="currentColor" />
              </div>
              <span className="font-semibold text-lg text-foreground">
                Pulse Ads
              </span>
            </Link>
            <p className="text-sm text-muted leading-relaxed max-w-xs">
              The next generation of creative production. Powered by AI,
              designed for marketing professionals.
            </p>
            {/* Social Icons */}
            <div className="flex items-center gap-3 pt-2">
              {["globe", "at", "code"].map((icon, i) => (
                <a
                  key={i}
                  href="#"
                  className="w-8 h-8 bg-surface border border-surface-border rounded-full flex items-center justify-center text-muted hover:text-foreground hover:border-muted transition-default"
                >
                  <span className="text-xs">
                    {icon === "globe" && "🌐"}
                    {icon === "at" && "@"}
                    {icon === "code" && "</>"}
                  </span>
                </a>
              ))}
            </div>
          </div>

          {/* Link Columns */}
          {Object.entries(footerLinks).map(([title, links]) => (
            <div key={title}>
              <h4 className="text-xs font-semibold uppercase tracking-wider text-foreground mb-4">
                {title}
              </h4>
              <ul className="space-y-3">
                {links.map((link) => (
                  <li key={link.label}>
                    <Link
                      href={link.href}
                      className="text-sm text-muted hover:text-foreground transition-default"
                    >
                      {link.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* Bottom Bar */}
        <div className="mt-16 pt-8 border-t border-surface-border flex flex-col sm:flex-row justify-between items-center gap-4">
          <p className="text-xs text-muted">
            © 2024 Pulse Ads AI. All rights reserved.
          </p>
          <div className="flex items-center gap-6">
            <Link
              href="#"
              className="text-xs text-muted hover:text-foreground transition-default"
            >
              Privacy Policy
            </Link>
            <Link
              href="#"
              className="text-xs text-muted hover:text-foreground transition-default"
            >
              Terms of Service
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
