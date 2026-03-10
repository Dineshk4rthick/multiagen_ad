"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Zap,
  LayoutDashboard,
  Wand2,
  Megaphone,
  BarChart3,
  FolderOpen,
  User,
} from "lucide-react";

const navItems = [
  { icon: LayoutDashboard, label: "Dashboard", href: "/dashboard" },
  { icon: Wand2, label: "Ad Generator", href: "/dashboard/generator" },
  { icon: Megaphone, label: "Campaigns", href: "/dashboard/campaigns" },
  { icon: BarChart3, label: "Analytics", href: "/dashboard/analytics" },
  { icon: FolderOpen, label: "Assets", href: "/dashboard/assets" },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="fixed left-0 top-0 bottom-0 w-56 bg-surface border-r border-surface-border flex flex-col z-40">
      {/* Logo */}
      <div className="p-5">
        <Link href="/" className="flex items-center gap-2">
          <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
            <Zap className="w-5 h-5 text-background" fill="currentColor" />
          </div>
          <span className="font-semibold text-base text-primary">
            Pulse Ads
          </span>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-3 space-y-1 mt-2">
        {navItems.map((item) => {
          const isActive =
            pathname === item.href ||
            (item.href !== "/dashboard" && pathname.startsWith(item.href));
          const isDashboardActive =
            item.href === "/dashboard" && pathname === "/dashboard";

          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-3 py-2.5 rounded-xl text-sm font-medium transition-default ${
                isActive || isDashboardActive
                  ? "bg-primary text-background"
                  : "text-muted hover:text-foreground hover:bg-surface-light"
              }`}
            >
              <item.icon className="w-4.5 h-4.5" />
              {item.label}
            </Link>
          );
        })}
      </nav>

      {/* User Profile */}
      <div className="p-4 border-t border-surface-border">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-full bg-gradient-to-br from-primary/30 to-primary/10 border border-surface-border flex items-center justify-center">
            <User className="w-4 h-4 text-primary" />
          </div>
          <div>
            <p className="text-sm font-medium text-foreground">Alex Rivera</p>
            <p className="text-xs text-muted">Pro Account</p>
          </div>
        </div>
      </div>
    </aside>
  );
}
