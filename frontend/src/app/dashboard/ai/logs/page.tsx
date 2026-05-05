"use client";

import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api-client";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { Activity, Clock, DollarSign, Cpu } from "lucide-react";

export default function AILogsPage() {
  const { isLoading } = useQuery({
    queryKey: ["aiLogs"],
    queryFn: () => api.models.list(),
  });

  const mockLogs = [
    { id: "1", model: "openai/gpt-4o", tokens_in: 1200, tokens_out: 3400, cost_usd: 0.028, latency_ms: 4200, status: "success", created_at: new Date().toISOString() },
    { id: "2", model: "groq/llama-3.1-70b", tokens_in: 800, tokens_out: 2100, cost_usd: 0.0, latency_ms: 1800, status: "success", created_at: new Date(Date.now() - 3600000).toISOString() },
    { id: "3", model: "anthropic/claude-sonnet-4-5", tokens_in: 1500, tokens_out: 4200, cost_usd: 0.045, latency_ms: 6100, status: "error", created_at: new Date(Date.now() - 7200000).toISOString() },
  ];

  const totalCost = mockLogs.reduce((s, l) => s + l.cost_usd, 0);
  const avgLatency = mockLogs.reduce((s, l) => s + l.latency_ms, 0) / mockLogs.length / 1000;
  const successRate = Math.round((mockLogs.filter((l) => l.status === "success").length / mockLogs.length) * 100);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight flex items-center gap-2">
          <Activity className="h-7 w-7 text-primary" /> AI Generation Logs
        </h1>
        <p className="text-muted-foreground mt-1">Track all AI generation calls, costs, and performance.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-4">
        {[
          { label: "Total Calls", value: mockLogs.length, icon: Cpu, color: "text-primary" },
          { label: "Total Cost", value: `$${totalCost.toFixed(3)}`, icon: DollarSign, color: "text-amber-500" },
          { label: "Avg Latency", value: `${avgLatency.toFixed(1)}s`, icon: Clock, color: "text-blue-500" },
          { label: "Success Rate", value: `${successRate}%`, icon: Activity, color: "text-emerald-500" },
        ].map((s) => (
          <Card key={s.label}>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium text-muted-foreground">{s.label}</CardTitle>
              <s.icon className={`h-4 w-4 ${s.color}`} />
            </CardHeader>
            <CardContent><div className="text-2xl font-bold">{s.value}</div></CardContent>
          </Card>
        ))}
      </div>

      <Card>
        <CardContent className="pt-6">
          {isLoading ? (
            <div className="space-y-3">{[1, 2, 3].map((i) => <Skeleton key={i} className="h-12 w-full" />)}</div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b text-muted-foreground">
                    <th className="text-left py-3 px-2 font-medium">Timestamp</th>
                    <th className="text-left py-3 px-2 font-medium">Model</th>
                    <th className="text-right py-3 px-2 font-medium">Tokens</th>
                    <th className="text-right py-3 px-2 font-medium">Cost</th>
                    <th className="text-right py-3 px-2 font-medium">Latency</th>
                    <th className="text-center py-3 px-2 font-medium">Status</th>
                  </tr>
                </thead>
                <tbody>
                  {mockLogs.map((log) => (
                    <tr key={log.id} className="border-b hover:bg-muted/50 transition-colors">
                      <td className="py-3 px-2 text-muted-foreground">{new Date(log.created_at).toLocaleString()}</td>
                      <td className="py-3 px-2 font-mono text-xs">{log.model}</td>
                      <td className="py-3 px-2 text-right">{log.tokens_in}→{log.tokens_out}</td>
                      <td className="py-3 px-2 text-right">{log.cost_usd > 0 ? `$${log.cost_usd.toFixed(4)}` : "Free"}</td>
                      <td className="py-3 px-2 text-right">{(log.latency_ms / 1000).toFixed(1)}s</td>
                      <td className="py-3 px-2 text-center">
                        <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${log.status === "success" ? "bg-emerald-100 text-emerald-700 dark:bg-emerald-900/30 dark:text-emerald-400" : "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400"}`}>
                          {log.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
