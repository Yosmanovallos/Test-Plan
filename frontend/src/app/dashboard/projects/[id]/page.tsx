"use client";

import { useQuery } from "@tanstack/react-query";
import { useParams } from "next/navigation";
import { api } from "@/lib/api-client";
import { Card, CardHeader, CardTitle, CardContent, CardDescription } from "@/components/ui/card";
import { StatusBadge } from "@/components/status-badge";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { ClipboardList, Plus, Sparkles } from "lucide-react";
import Link from "next/link";

export default function ProjectDetailPage() {
  const params = useParams();
  const projectId = params.id as string;

  const { data: project, isLoading: loadingProject } = useQuery({
    queryKey: ["project", projectId],
    queryFn: () => api.projects.get(projectId),
  });

  const { data: plans, isLoading: loadingPlans } = useQuery({
    queryKey: ["testPlans", projectId],
    queryFn: () => api.testPlans.list(projectId),
    enabled: !!projectId,
  });

  if (loadingProject) {
    return <div className="flex items-center justify-center py-12 text-muted-foreground">Loading...</div>;
  }

  return (
    <div className="space-y-6">
      {/* Project Header */}
      <div className="flex items-center justify-between">
        <div>
          <div className="flex items-center gap-3">
            <h1 className="text-3xl font-bold tracking-tight">{project?.name}</h1>
            <StatusBadge status={project?.status || "ACTIVE"} />
          </div>
          <p className="text-muted-foreground mt-1">{project?.description || "No description"}</p>
        </div>
      </div>

      {/* Test Plans Section */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-semibold">Test Plans</h2>
          <Link href="/dashboard/test-plans">
            <Button size="sm">
              <Plus className="mr-2 h-4 w-4" /> New Plan
            </Button>
          </Link>
        </div>

        {loadingPlans ? (
          <p className="text-muted-foreground">Loading plans...</p>
        ) : (
          <div className="grid gap-3">
            {plans?.map((plan) => (
              <Card key={plan.id} className="hover:shadow-md transition-shadow">
                <CardHeader className="py-4">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <ClipboardList className="h-5 w-5 text-primary" />
                      <div>
                        <CardTitle className="text-base">{plan.name}</CardTitle>
                        <CardDescription className="text-xs">v{plan.version}</CardDescription>
                      </div>
                    </div>
                    <div className="flex items-center gap-2">
                      {plan.ai_generated && (
                        <Badge variant="secondary" className="gap-1">
                          <Sparkles className="h-3 w-3" /> AI
                        </Badge>
                      )}
                      <StatusBadge status={plan.status} />
                    </div>
                  </div>
                </CardHeader>
              </Card>
            ))}
            {plans?.length === 0 && (
              <p className="text-muted-foreground text-center py-8">No test plans yet for this project.</p>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
