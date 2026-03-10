"use client";

import Link from "next/link";
import { Zap } from "lucide-react";
import { useState } from "react";

export default function Navbar() {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-background/80 backdrop-blur-xl border-b border-surface-border">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2">
            <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
              <Zap className="w-5 h-5 text-background" fill="currentColor" />
            </div>
            <span className="font-semibold text-lg text-foreground">
              Pulse Ads
            </span>
          </Link>

          {/* Desktop Nav Links */}
          <div className="hidden md:flex items-center gap-8">
            <Link
              href="#"
              className="text-sm text-muted hover:text-foreground transition-default"
            >
              Product
            </Link>
            <Link
              href="#features"
              className="text-sm text-muted hover:text-foreground transition-default"
            >
              Features
            </Link>
            <Link
              href="#pricing"
              className="text-sm text-muted hover:text-foreground transition-default"
            >
              Pricing
            </Link>
            <Link
              href="#"
              className="text-sm text-muted hover:text-foreground transition-default"
            >
              Docs
            </Link>
          </div>

          {/* Right Side */}
          <div className="hidden md:flex items-center gap-4">
            <Link
              href="/login"
              className="text-sm text-muted hover:text-foreground transition-default"
            >
              Login
            </Link>
            <Link
              href="/dashboard"
              className="px-4 py-2 bg-primary text-background text-sm font-medium rounded-full hover:bg-primary-hover transition-default"
            >
              Generate Ad
            </Link>
          </div>

          {/* Mobile hamburger */}
          <button
            className="md:hidden text-foreground"
            onClick={() => setMobileOpen(!mobileOpen)}
          >
            <svg
              className="w-6 h-6"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              {mobileOpen ? (
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M6 18L18 6M6 6l12 12"
                />
              ) : (
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M4 6h16M4 12h16M4 18h16"
                />
              )}
            </svg>
          </button>
        </div>
      </div>

      {/* Mobile Menu */}
      {mobileOpen && (
        <div className="md:hidden bg-surface border-t border-surface-border">
          <div className="px-4 py-4 space-y-3">
            <Link
              href="#"
              className="block text-sm text-muted hover:text-foreground"
            >
              Product
            </Link>
            <Link
              href="#features"
              className="block text-sm text-muted hover:text-foreground"
            >
              Features
            </Link>
            <Link
              href="#pricing"
              className="block text-sm text-muted hover:text-foreground"
            >
              Pricing
            </Link>
            <Link
              href="#"
              className="block text-sm text-muted hover:text-foreground"
            >
              Docs
            </Link>
            <hr className="border-surface-border" />
            <Link
              href="/login"
              className="block text-sm text-muted hover:text-foreground"
            >
              Login
            </Link>
            <Link
              href="/dashboard"
              className="block w-full text-center px-4 py-2 bg-primary text-background text-sm font-medium rounded-full"
            >
              Generate Ad
            </Link>
          </div>
        </div>
      )}
    </nav>
  );
}
