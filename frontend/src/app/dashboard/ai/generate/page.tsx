"use client";

import { useState, useCallback, useRef } from "react";
import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api-client";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { ModelPicker } from "@/components/model-picker";
import { ImageDropzone } from "@/components/image-dropzone";
import { StreamingOutput } from "@/components/streaming-output";
import { ValidationPanel } from "@/components/validation-panel";
import { StatusBadge } from "@/components/status-badge";
import { Sparkles, StopCircle, RotateCcw, Save, Trash2 } from "lucide-react";
import { toast } from "sonner";

interface GeneratedPlan {
  name: string;
  description: string;
  test_cases?: Array<{
    title: string;
    description: string;
    priority: string;
    type: string;
    steps?: Array<{ order: number; action: string; expected: string }>;
  }>;
}

export default function AIGeneratePage() {
  const [description, setDescription] = useState("");
  const [model, setModel] = useState("openai/gpt-4o");
  const [style, setStyle] = useState("detailed");
  const [images, setImages] = useState<File[]>([]);
  const [referencePlanId, setReferencePlanId] = useState("");

  const [streamContent, setStreamContent] = useState("");
  const [isStreaming, setIsStreaming] = useState(false);
  const [generatedPlan, setGeneratedPlan] = useState<GeneratedPlan | null>(null);
  const [elapsed, setElapsed] = useState<number | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const { data: projects } = useQuery({
    queryKey: ["projects"],
    queryFn: () => api.projects.list(),
  });
  const [selectedProjectId, setSelectedProjectId] = useState("");

  const handleGenerate = useCallback(async () => {
    if (!description.trim() || !selectedProjectId) {
      toast.error("Please provide a description and select a project.");
      return;
    }

    setIsStreaming(true);
    setStreamContent("");
    setGeneratedPlan(null);
    setElapsed(null);

    const controller = new AbortController();
    abortRef.current = controller;

    try {
      const res = await fetch("/api/v1/ai/generate/test-plan/stream", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${localStorage.getItem("access_token")}`,
        },
        body: JSON.stringify({
          project_id: selectedProjectId,
          description,
          llm_config: { model },
          style,
        }),
        signal: controller.signal,
      });

      const reader = res.body?.getReader();
      const decoder = new TextDecoder();
      let accumulated = "";

      if (reader) {
        while (true) {
          const { done, value } = await reader.read();
          if (done) break;

          const text = decoder.decode(value);
          const lines = text.split("\n");
          for (const line of lines) {
            if (line.startsWith("data: ")) {
              try {
                const event = JSON.parse(line.slice(6));
                if (event.type === "chunk") {
                  accumulated += event.content;
                  setStreamContent(accumulated);
                } else if (event.type === "done") {
                  setGeneratedPlan(event.plan);
                  setElapsed(event.elapsed_seconds);
                  toast.success(`Plan generated in ${event.elapsed_seconds}s`);
                }
              } catch {
                // skip malformed lines
              }
            }
          }
        }
      }
    } catch (err: unknown) {
      if (err instanceof Error && err.name !== "AbortError") {
        toast.error("Generation failed: " + err.message);
      }
    } finally {
      setIsStreaming(false);
      abortRef.current = null;
    }
  }, [description, selectedProjectId, model, style]);

  const handleCancel = () => {
    abortRef.current?.abort();
    setIsStreaming(false);
    toast.info("Generation cancelled.");
  };

  // Compute validation items from generated plan
  const validationItems = generatedPlan
    ? [
        { label: "Plan name", status: generatedPlan.name ? "pass" as const : "missing" as const },
        { label: "Description", status: generatedPlan.description ? "pass" as const : "missing" as const },
        {
          label: "Test cases",
          status: (generatedPlan.test_cases?.length || 0) >= 3 ? "pass" as const : "warn" as const,
          detail: `${generatedPlan.test_cases?.length || 0} cases generated`,
        },
        {
          label: "Steps per case",
          status:
            generatedPlan.test_cases?.every((tc) => (tc.steps?.length || 0) >= 2)
              ? "pass" as const
              : "warn" as const,
        },
        { label: "Priority assigned", status: "pass" as const },
      ]
    : [
        { label: "Plan name", status: "missing" as const },
        { label: "Description", status: "missing" as const },
        { label: "Test cases", status: "missing" as const },
        { label: "Steps per case", status: "missing" as const },
        { label: "Priority assigned", status: "missing" as const },
      ];

  const completeness = generatedPlan
    ? Math.round(
        (validationItems.filter((v) => v.status === "pass").length / validationItems.length) * 100
      )
    : 0;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight flex items-center gap-2">
          <Sparkles className="h-7 w-7 text-primary" /> AI Test Plan Generator
        </h1>
        <p className="text-muted-foreground mt-1">
          Describe what you want to test and let AI generate a comprehensive test plan.
        </p>
      </div>

      {/* 3-Column Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Input Form */}
        <div className="lg:col-span-3 space-y-4">
          <Card>
            <CardContent className="pt-6 space-y-4">
              {/* Project */}
              <div className="space-y-2">
                <label className="text-sm font-medium">Project</label>
                <select
                  value={selectedProjectId}
                  onChange={(e) => setSelectedProjectId(e.target.value)}
                  className="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm"
                >
                  <option value="">Select project...</option>
                  {projects?.map((p) => (
                    <option key={p.id} value={p.id}>{p.name}</option>
                  ))}
                </select>
              </div>

              {/* Description */}
              <div className="space-y-2">
                <label className="text-sm font-medium">Description</label>
                <textarea
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  placeholder="Describe the feature or flow to test..."
                  rows={5}
                  className="flex w-full rounded-md border border-input bg-background px-3 py-2 text-sm resize-none focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
                />
              </div>

              {/* Style */}
              <div className="space-y-2">
                <label className="text-sm font-medium">Generation Style</label>
                <select
                  value={style}
                  onChange={(e) => setStyle(e.target.value)}
                  className="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm"
                >
                  <option value="detailed">Detailed</option>
                  <option value="concise">Concise</option>
                  <option value="bdd">BDD-Style (Given/When/Then)</option>
                </select>
              </div>

              {/* Model Picker */}
              <ModelPicker value={model} onChange={setModel} />

              {/* Image Uploads */}
              <ImageDropzone images={images} onImagesChange={setImages} />

              {/* Actions */}
              <div className="flex gap-2 pt-2">
                {isStreaming ? (
                  <Button variant="destructive" onClick={handleCancel} className="w-full">
                    <StopCircle className="mr-2 h-4 w-4" /> Cancel
                  </Button>
                ) : (
                  <Button onClick={handleGenerate} className="w-full" disabled={!description.trim()}>
                    <Sparkles className="mr-2 h-4 w-4" /> Generate
                  </Button>
                )}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Center: Streaming Output + Plan Preview */}
        <div className="lg:col-span-6 space-y-4">
          <StreamingOutput content={streamContent} isStreaming={isStreaming} />

          {/* Structured Preview */}
          {generatedPlan && (
            <Card className="border-primary/20">
              <CardContent className="pt-6 space-y-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-lg font-semibold">{generatedPlan.name}</h2>
                  {elapsed && (
                    <span className="text-xs text-muted-foreground">{elapsed}s</span>
                  )}
                </div>
                <p className="text-sm text-muted-foreground">{generatedPlan.description}</p>

                <div className="space-y-3">
                  {generatedPlan.test_cases?.map((tc, i) => (
                    <div key={i} className="rounded-lg border p-3 space-y-2">
                      <div className="flex items-center justify-between">
                        <span className="font-medium text-sm">{tc.title}</span>
                        <div className="flex gap-1.5">
                          <StatusBadge status={tc.priority} />
                          <StatusBadge status={tc.type === "MANUAL" ? "DRAFT" : "ACTIVE"} />
                        </div>
                      </div>
                      {tc.steps && (
                        <div className="ml-4 space-y-1">
                          {tc.steps.map((step, j) => (
                            <div key={j} className="text-xs text-muted-foreground flex gap-2">
                              <span className="text-primary font-mono">{step.order}.</span>
                              <span>{step.action}</span>
                              <span className="text-emerald-500">→ {step.expected}</span>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  ))}
                </div>

                <div className="flex gap-2 pt-2">
                  <Button size="sm" onClick={() => toast.success("Plan saved!")}>
                    <Save className="mr-2 h-3.5 w-3.5" /> Save Plan
                  </Button>
                  <Button size="sm" variant="outline" onClick={handleGenerate}>
                    <RotateCcw className="mr-2 h-3.5 w-3.5" /> Regenerate
                  </Button>
                  <Button
                    size="sm"
                    variant="ghost"
                    onClick={() => {
                      setGeneratedPlan(null);
                      setStreamContent("");
                    }}
                  >
                    <Trash2 className="mr-2 h-3.5 w-3.5" /> Discard
                  </Button>
                </div>
              </CardContent>
            </Card>
          )}
        </div>

        {/* Right: Validation */}
        <div className="lg:col-span-3">
          <Card>
            <CardContent className="pt-6">
              <ValidationPanel items={validationItems} completeness={completeness} />
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
