"use client";

import { cn } from "@/lib/utils";
import { CheckCircle2, AlertCircle, Circle } from "lucide-react";

interface ValidationItem {
  label: string;
  status: "pass" | "warn" | "missing";
  detail?: string;
}

interface ValidationPanelProps {
  items: ValidationItem[];
  completeness: number; // 0–100
  className?: string;
}

export function ValidationPanel({ items, completeness, className }: ValidationPanelProps) {
  const statusIcon = {
    pass: <CheckCircle2 className="h-4 w-4 text-emerald-500" />,
    warn: <AlertCircle className="h-4 w-4 text-amber-500" />,
    missing: <Circle className="h-4 w-4 text-muted-foreground" />,
  };

  const completenessColor =
    completeness >= 80 ? "text-emerald-500" : completeness >= 50 ? "text-amber-500" : "text-red-500";

  return (
    <div className={cn("space-y-4", className)}>
      <div className="text-sm font-medium">Validation</div>

      {/* Completeness Score */}
      <div className="rounded-lg border p-4 space-y-2">
        <div className="flex items-center justify-between text-sm">
          <span className="text-muted-foreground">Completeness</span>
          <span className={cn("text-2xl font-bold", completenessColor)}>{completeness}%</span>
        </div>
        <div className="h-2 rounded-full bg-muted overflow-hidden">
          <div
            className={cn("h-full rounded-full transition-all duration-500", {
              "bg-emerald-500": completeness >= 80,
              "bg-amber-500": completeness >= 50 && completeness < 80,
              "bg-red-500": completeness < 50,
            })}
            style={{ width: `${completeness}%` }}
          />
        </div>
      </div>

      {/* Checks */}
      <div className="space-y-2">
        {items.map((item, i) => (
          <div key={i} className="flex items-start gap-2 text-sm">
            {statusIcon[item.status]}
            <div>
              <span className={cn(item.status === "missing" && "text-muted-foreground")}>
                {item.label}
              </span>
              {item.detail && (
                <p className="text-xs text-muted-foreground">{item.detail}</p>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
