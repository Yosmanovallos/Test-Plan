"use client";

import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useState } from "react";
import { api } from "@/lib/api-client";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent } from "@/components/ui/card";
import { StatusBadge } from "@/components/status-badge";
import { Badge } from "@/components/ui/badge";
import { Plus } from "lucide-react";

export default function TestCasesPage() {
  const queryClient = useQueryClient();
  const [showCreate, setShowCreate] = useState(false);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [selectedPlanId, setSelectedPlanId] = useState("");
  const [filterProjectId, setFilterProjectId] = useState("");

  const { data: projects } = useQuery({
    queryKey: ["projects"],
    queryFn: () => api.projects.list(),
  });

  const { data: plans } = useQuery({
    queryKey: ["testPlans", filterProjectId],
    queryFn: () => api.testPlans.list(filterProjectId),
    enabled: !!filterProjectId,
  });

  const { data: cases, isLoading } = useQuery({
    queryKey: ["testCases", selectedPlanId],
    queryFn: () => api.testCases.list(selectedPlanId),
    enabled: !!selectedPlanId,
  });

  const createMutation = useMutation({
    mutationFn: (data: Record<string, unknown>) => api.testCases.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["testCases"] });
      setShowCreate(false);
      setTitle("");
      setDescription("");
    },
  });

  const priorityColor: Record<string, string> = {
    HIGH: "text-red-500",
    MEDIUM: "text-amber-500",
    LOW: "text-blue-500",
    CRITICAL: "text-red-700",
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Test Cases</h1>
          <p className="text-muted-foreground mt-1">Manage individual test cases</p>
        </div>
        <Button onClick={() => setShowCreate(!showCreate)} disabled={!selectedPlanId}>
          <Plus className="mr-2 h-4 w-4" /> New Case
        </Button>
      </div>

      {/* Filters */}
      <div className="flex gap-4 items-center flex-wrap">
        <select
          className="flex h-10 rounded-md border border-input bg-background px-3 py-2 text-sm"
          value={filterProjectId}
          onChange={(e) => { setFilterProjectId(e.target.value); setSelectedPlanId(""); }}
        >
          <option value="">Select Project...</option>
          {projects?.map((p) => <option key={p.id} value={p.id}>{p.name}</option>)}
        </select>
        <select
          className="flex h-10 rounded-md border border-input bg-background px-3 py-2 text-sm"
          value={selectedPlanId}
          onChange={(e) => setSelectedPlanId(e.target.value)}
          disabled={!filterProjectId}
        >
          <option value="">Select Plan...</option>
          {plans?.map((p) => <option key={p.id} value={p.id}>{p.name}</option>)}
        </select>
      </div>

      {showCreate && selectedPlanId && (
        <Card className="border-primary/20">
          <CardContent className="pt-6">
            <form
              onSubmit={(e) => {
                e.preventDefault();
                createMutation.mutate({ test_plan_id: selectedPlanId, title, description });
              }}
              className="grid grid-cols-1 md:grid-cols-2 gap-4"
            >
              <Input placeholder="Test Case Title" value={title} onChange={(e) => setTitle(e.target.value)} />
              <Input placeholder="Description" value={description} onChange={(e) => setDescription(e.target.value)} />
              <div className="md:col-span-2 flex gap-2 justify-end">
                <Button variant="outline" type="button" onClick={() => setShowCreate(false)}>Cancel</Button>
                <Button type="submit" disabled={createMutation.isPending}>Create Case</Button>
              </div>
            </form>
          </CardContent>
        </Card>
      )}

      {!selectedPlanId ? (
        <p className="text-muted-foreground text-center py-12">Select a project and plan to view test cases.</p>
      ) : isLoading ? (
        <p className="text-muted-foreground text-center py-12">Loading...</p>
      ) : (
        <div className="space-y-3">
          {cases?.map((tc) => (
            <Card key={tc.id} className="hover:shadow-md transition-shadow">
              <CardContent className="py-4 flex items-center justify-between">
                <div>
                  <h3 className="font-semibold">{tc.title}</h3>
                  <p className="text-sm text-muted-foreground line-clamp-1">{tc.description || "No description"}</p>
                </div>
                <div className="flex items-center gap-2">
                  <Badge variant="outline" className={priorityColor[tc.priority] || ""}>
                    {tc.priority}
                  </Badge>
                  <Badge variant="outline">{tc.type}</Badge>
                  <StatusBadge status={tc.status} />
                </div>
              </CardContent>
            </Card>
          ))}
          {cases?.length === 0 && (
            <p className="text-muted-foreground text-center py-8">No test cases for this plan.</p>
          )}
        </div>
      )}
    </div>
  );
}
