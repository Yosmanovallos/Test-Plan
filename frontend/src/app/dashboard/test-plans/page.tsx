"use client";

import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useState } from "react";
import { api } from "@/lib/api-client";
import { useAppStore } from "@/stores";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent } from "@/components/ui/card";
import { StatusBadge } from "@/components/status-badge";
import { Badge } from "@/components/ui/badge";
import { Plus, Sparkles } from "lucide-react";

export default function TestPlansPage() {
  const queryClient = useQueryClient();
  const { selectedProjectId } = useAppStore();
  const [showCreate, setShowCreate] = useState(false);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");

  const { data: projects } = useQuery({
    queryKey: ["projects"],
    queryFn: () => api.projects.list(),
  });

  const [filterProjectId, setFilterProjectId] = useState<string>("");
  const activeProjectId = filterProjectId || selectedProjectId || "";

  const { data: plans, isLoading } = useQuery({
    queryKey: ["testPlans", activeProjectId],
    queryFn: () => api.testPlans.list(activeProjectId),
    enabled: !!activeProjectId,
  });

  const createMutation = useMutation({
    mutationFn: (data: Record<string, unknown>) => api.testPlans.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["testPlans"] });
      setShowCreate(false);
      setName("");
      setDescription("");
    },
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Test Plans</h1>
          <p className="text-muted-foreground mt-1">Organize and manage your test plans</p>
        </div>
        <Button onClick={() => setShowCreate(!showCreate)} disabled={!activeProjectId}>
          <Plus className="mr-2 h-4 w-4" /> New Plan
        </Button>
      </div>

      {/* Filter */}
      <div className="flex gap-4 items-center">
        <select
          className="flex h-10 rounded-md border border-input bg-background px-3 py-2 text-sm"
          value={filterProjectId}
          onChange={(e) => setFilterProjectId(e.target.value)}
        >
          <option value="">Select Project...</option>
          {projects?.map((p) => (
            <option key={p.id} value={p.id}>{p.name}</option>
          ))}
        </select>
      </div>

      {showCreate && activeProjectId && (
        <Card className="border-primary/20">
          <CardContent className="pt-6">
            <form
              onSubmit={(e) => {
                e.preventDefault();
                createMutation.mutate({ project_id: activeProjectId, name, description });
              }}
              className="grid grid-cols-1 md:grid-cols-2 gap-4"
            >
              <Input placeholder="Plan Name" value={name} onChange={(e) => setName(e.target.value)} />
              <Input placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} />
              <div className="md:col-span-2 flex gap-2 justify-end">
                <Button variant="outline" type="button" onClick={() => setShowCreate(false)}>Cancel</Button>
                <Button type="submit" disabled={createMutation.isPending}>Create Plan</Button>
              </div>
            </form>
          </CardContent>
        </Card>
      )}

      {!activeProjectId ? (
        <p className="text-muted-foreground text-center py-12">Select a project to view test plans.</p>
      ) : isLoading ? (
        <p className="text-muted-foreground text-center py-12">Loading...</p>
      ) : (
        <div className="space-y-3">
          {plans?.map((plan) => (
            <Card key={plan.id} className="hover:shadow-md transition-shadow">
              <CardContent className="py-4 flex items-center justify-between">
                <div>
                  <h3 className="font-semibold">{plan.name}</h3>
                  <p className="text-sm text-muted-foreground">{plan.description || "No description"}</p>
                  <p className="text-xs text-muted-foreground mt-1">v{plan.version}</p>
                </div>
                <div className="flex items-center gap-2">
                  {plan.ai_generated && (
                    <Badge variant="secondary" className="gap-1">
                      <Sparkles className="h-3 w-3" /> AI Generated
                    </Badge>
                  )}
                  <StatusBadge status={plan.status} />
                </div>
              </CardContent>
            </Card>
          ))}
          {plans?.length === 0 && (
            <p className="text-muted-foreground text-center py-8">No test plans for this project.</p>
          )}
        </div>
      )}
    </div>
  );
}
