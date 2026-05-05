"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { cn } from "@/lib/utils";
import { useAppStore } from "@/stores";
import {
  FolderKanban,
  ClipboardList,
  TestTube2,
  Play,
  FileText,
  Bug,
  Sparkles,
  LayoutDashboard,
  ChevronLeft,
  ChevronRight,
  Camera,
  Activity,
  Settings,
} from "lucide-react";
import { Button } from "@/components/ui/button";

const navItems = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/dashboard/projects", label: "Projects", icon: FolderKanban },
  { href: "/dashboard/test-plans", label: "Test Plans", icon: ClipboardList },
  { href: "/dashboard/test-cases", label: "Test Cases", icon: TestTube2 },
  { href: "/dashboard/executions", label: "Executions", icon: Play },
  { href: "/dashboard/documents", label: "Documents", icon: FileText },
  { href: "/dashboard/defects", label: "Defects", icon: Bug },
  { href: "/dashboard/ai/generate", label: "AI Generate", icon: Sparkles },
  { href: "/dashboard/ai/from-image", label: "Image → Cases", icon: Camera },
  { href: "/dashboard/ai/logs", label: "AI Logs", icon: Activity },
  { href: "/dashboard/settings/ai", label: "AI Settings", icon: Settings },
];

export function Sidebar() {
  const pathname = usePathname();
  const { sidebarOpen, toggleSidebar } = useAppStore();

  return (
    <aside
      className={cn(
        "fixed left-0 top-0 z-40 h-screen border-r bg-card transition-all duration-300",
        sidebarOpen ? "w-64" : "w-16"
      )}
    >
      {/* Logo */}
      <div className="flex h-16 items-center justify-between border-b px-4">
        {sidebarOpen && (
          <div className="flex items-center gap-2">
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary">
              <TestTube2 className="h-4 w-4 text-primary-foreground" />
            </div>
            <span className="text-lg font-bold bg-gradient-to-r from-primary to-blue-400 bg-clip-text text-transparent">
              TestHub
            </span>
          </div>
        )}
        <Button variant="ghost" size="icon" onClick={toggleSidebar} className="h-8 w-8">
          {sidebarOpen ? <ChevronLeft className="h-4 w-4" /> : <ChevronRight className="h-4 w-4" />}
        </Button>
      </div>

      {/* Navigation */}
      <nav className="space-y-1 p-2 mt-2">
        {navItems.map((item) => {
          const isActive = pathname === item.href || pathname?.startsWith(item.href + "/");
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-all",
                isActive
                  ? "bg-primary/10 text-primary"
                  : "text-muted-foreground hover:bg-accent hover:text-accent-foreground"
              )}
            >
              <item.icon className={cn("h-5 w-5 shrink-0", isActive && "text-primary")} />
              {sidebarOpen && <span>{item.label}</span>}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
