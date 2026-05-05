"use client";

import { cn } from "@/lib/utils";
import { Terminal } from "lucide-react";

interface StreamingOutputProps {
  content: string;
  isStreaming: boolean;
  className?: string;
}

export function StreamingOutput({ content, isStreaming, className }: StreamingOutputProps) {
  return (
    <div className={cn("space-y-2", className)}>
      <div className="flex items-center gap-2 text-sm font-medium">
        <Terminal className="h-4 w-4 text-primary" />
        <span>Generation Output</span>
        {isStreaming && (
          <span className="flex items-center gap-1 text-xs text-primary animate-pulse">
            <span className="h-2 w-2 rounded-full bg-primary animate-pulse" />
            Streaming...
          </span>
        )}
      </div>
      <div className="relative rounded-lg border bg-muted/50 p-4 font-mono text-xs leading-relaxed overflow-auto max-h-[500px]">
        {content ? (
          <pre className="whitespace-pre-wrap break-words text-foreground">
            {content}
            {isStreaming && <span className="inline-block w-2 h-4 bg-primary animate-pulse ml-0.5" />}
          </pre>
        ) : (
          <p className="text-muted-foreground italic">
            Output will appear here once generation starts...
          </p>
        )}
      </div>
    </div>
  );
}
