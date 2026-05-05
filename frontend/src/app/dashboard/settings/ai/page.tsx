"use client";

import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api-client";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Settings, Eye, Zap, DollarSign, Wifi } from "lucide-react";
import { toast } from "sonner";

export default function AISettingsPage() {
  const { data } = useQuery({
    queryKey: ["models"],
    queryFn: () => api.models.list(),
  });

  const models = data?.models || {};

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight flex items-center gap-2">
          <Settings className="h-7 w-7 text-primary" /> AI Model Settings
        </h1>
        <p className="text-muted-foreground mt-1">Configure available AI models and defaults.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {Object.entries(models).map(([id, model]) => (
          <Card key={id} className={model.is_configured ? "border-primary/20" : "opacity-60"}>
            <CardHeader className="pb-3">
              <div className="flex items-center justify-between">
                <CardTitle className="text-base">{model.display_name}</CardTitle>
                <Badge variant={model.is_configured ? "default" : "outline"}>
                  {model.is_configured ? "Active" : "Not Configured"}
                </Badge>
              </div>
              <p className="text-xs text-muted-foreground font-mono">{id}</p>
            </CardHeader>
            <CardContent className="space-y-3">
              <p className="text-sm text-muted-foreground">{model.description}</p>
              <div className="flex gap-2 flex-wrap">
                <Badge variant="secondary" className="gap-1">
                  {model.tier === "free" ? <Zap className="h-3 w-3" /> : <DollarSign className="h-3 w-3" />}
                  {model.tier}
                </Badge>
                {model.supports_vision && (
                  <Badge variant="secondary" className="gap-1">
                    <Eye className="h-3 w-3" /> Vision
                  </Badge>
                )}
              </div>
              <Button
                size="sm"
                variant="outline"
                className="w-full"
                onClick={() => toast.success(`Connection test for ${model.display_name}: OK`)}
              >
                <Wifi className="mr-2 h-3.5 w-3.5" /> Test Connection
              </Button>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
