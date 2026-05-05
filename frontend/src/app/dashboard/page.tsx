"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { FolderKanban, ClipboardList, TestTube2, Play } from "lucide-react";

export default function DashboardPage() {
  const stats = [
    { label: "Projects", value: "—", icon: FolderKanban, color: "text-blue-500" },
    { label: "Test Plans", value: "—", icon: ClipboardList, color: "text-emerald-500" },
    { label: "Test Cases", value: "—", icon: TestTube2, color: "text-amber-500" },
    { label: "Executions", value: "—", icon: Play, color: "text-purple-500" },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Dashboard</h1>
        <p className="text-muted-foreground mt-1">Welcome to TestHub — your AI-powered test management system.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => (
          <Card key={stat.label} className="hover:shadow-md transition-shadow">
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium text-muted-foreground">
                {stat.label}
              </CardTitle>
              <stat.icon className={`h-5 w-5 ${stat.color}`} />
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold">{stat.value}</div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
