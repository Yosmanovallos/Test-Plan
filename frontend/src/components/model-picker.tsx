"use client";

import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api-client";
import { cn } from "@/lib/utils";
import { useAppStore } from "@/stores";
import { Sparkles, Eye, Zap, DollarSign } from "lucide-react";

interface ModelPickerProps {
  value: string;
  onChange: (modelId: string) => void;
  visionOnly?: boolean;
  className?: string;
}

const tierConfig: Record<string, { label: string; icon: typeof DollarSign; color: string }> = {
  paid: { label: "Paid", icon: DollarSign, color: "text-amber-500" },
  free: { label: "Free", icon: Zap, color: "text-emerald-500" },
};

export function ModelPicker({ value, onChange, visionOnly = false, className }: ModelPickerProps) {
  const { data } = useQuery({
    queryKey: ["models"],
    queryFn: () => api.models.list(),
    staleTime: 60000,
  });

  const models = data?.models || {};
  const filteredModels = Object.entries(models).filter(
    ([, m]) => (!visionOnly || m.supports_vision) && m.is_configured
  );

  return (
    <div className={cn("space-y-2", className)}>
      <label className="text-sm font-medium flex items-center gap-1.5">
        <Sparkles className="h-3.5 w-3.5 text-primary" /> AI Model
      </label>
      <select
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
      >
        {filteredModels.length === 0 && (
          <option value="">No models configured</option>
        )}
        {filteredModels.map(([id, model]) => {
          const tier = tierConfig[model.tier] || tierConfig.paid;
          return (
            <option key={id} value={id}>
              {model.display_name} [{tier.label}] {model.supports_vision ? "👁️" : ""}
            </option>
          );
        })}
      </select>
      {value && models[value] && (
        <div className="flex items-center gap-2 text-xs text-muted-foreground">
          {models[value].supports_vision && (
            <span className="flex items-center gap-1">
              <Eye className="h-3 w-3" /> Vision
            </span>
          )}
          <span className={tierConfig[models[value].tier]?.color}>
            {tierConfig[models[value].tier]?.label || "Paid"} tier
          </span>
        </div>
      )}
    </div>
  );
}
