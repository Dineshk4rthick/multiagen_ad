import Link from "next/link";
import { Zap } from "lucide-react";

export default function LoginPage() {
  return (
    <div className="min-h-screen bg-background flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        {/* Logo */}
        <div className="flex items-center justify-center gap-2 mb-8">
          <div className="w-10 h-10 bg-primary rounded-xl flex items-center justify-center">
            <Zap className="w-6 h-6 text-background" fill="currentColor" />
          </div>
          <span className="font-bold text-xl text-foreground">Pulse Ads</span>
        </div>

        {/* Card */}
        <div className="bg-surface border border-surface-border rounded-2xl p-8">
          <div className="text-center mb-8">
            <h1 className="text-2xl font-bold mb-2">Welcome back</h1>
            <p className="text-sm text-muted">
              Sign in to your account to continue
            </p>
          </div>

          <form className="space-y-4">
            <div>
              <label className="text-sm text-muted block mb-2">Email</label>
              <input
                type="email"
                placeholder="you@example.com"
                className="w-full bg-surface-light border border-surface-border rounded-xl px-4 py-3 text-sm text-foreground placeholder:text-muted/50 focus:outline-none focus:border-primary/50 transition-default"
              />
            </div>

            <div>
              <label className="text-sm text-muted block mb-2">Password</label>
              <input
                type="password"
                placeholder="••••••••"
                className="w-full bg-surface-light border border-surface-border rounded-xl px-4 py-3 text-sm text-foreground placeholder:text-muted/50 focus:outline-none focus:border-primary/50 transition-default"
              />
            </div>

            <div className="flex items-center justify-between">
              <label className="flex items-center gap-2 cursor-pointer">
                <input
                  type="checkbox"
                  className="w-4 h-4 rounded border-surface-border accent-primary"
                />
                <span className="text-xs text-muted">Remember me</span>
              </label>
              <a href="#" className="text-xs text-primary hover:underline">
                Forgot password?
              </a>
            </div>

            <Link
              href="/dashboard"
              className="block w-full text-center px-4 py-3 bg-primary text-background font-medium rounded-xl hover:bg-primary-hover transition-default"
            >
              Sign In
            </Link>
          </form>

          <div className="mt-6 text-center">
            <p className="text-sm text-muted">
              Don&apos;t have an account?{" "}
              <Link
                href="/dashboard"
                className="text-primary hover:underline font-medium"
              >
                Sign up for free
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
