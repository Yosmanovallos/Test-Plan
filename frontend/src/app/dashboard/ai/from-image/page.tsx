"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { ImageDropzone } from "@/components/image-dropzone";
import { ModelPicker } from "@/components/model-picker";
import { StatusBadge } from "@/components/status-badge";
import { Camera, Sparkles, Save, CheckSquare, Square } from "lucide-react";
import { toast } from "sonner";

interface SuggestedCase {
  title: string;
  description: string;
  priority: string;
  selected: boolean;
}

export default function FromImagePage() {
  const [images, setImages] = useState<File[]>([]);
  const [model, setModel] = useState("openai/gpt-4o");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [detectedElements, setDetectedElements] = useState<string[]>([]);
  const [suggestedCases, setSuggestedCases] = useState<SuggestedCase[]>([]);

  const handleAnalyze = async () => {
    if (images.length === 0) {
      toast.error("Please upload at least one screenshot.");
      return;
    }
    setIsAnalyzing(true);

    // Simulate vision analysis
    await new Promise((r) => setTimeout(r, 2000));

    setDetectedElements([
      "Login Form (email + password fields)",
      "Submit Button",
      "Navigation Menu (5 items)",
      "Data Table with pagination",
      "Search Input",
      "User Avatar dropdown",
    ]);

    setSuggestedCases([
      { title: "Verify login form validation", description: "Test email and password field validations", priority: "HIGH", selected: true },
      { title: "Verify successful login flow", description: "Login with valid credentials and verify redirect", priority: "HIGH", selected: true },
      { title: "Verify navigation menu items", description: "Click each nav item and verify correct page loads", priority: "MEDIUM", selected: true },
      { title: "Verify data table pagination", description: "Navigate through table pages and verify data loads", priority: "MEDIUM", selected: true },
      { title: "Verify search functionality", description: "Enter search query and verify filtered results", priority: "MEDIUM", selected: false },
      { title: "Verify user dropdown actions", description: "Click avatar and verify dropdown menu options", priority: "LOW", selected: false },
    ]);

    setIsAnalyzing(false);
    toast.success("Analysis complete! Review suggested test cases.");
  };

  const toggleCase = (index: number) => {
    setSuggestedCases((prev) =>
      prev.map((c, i) => (i === index ? { ...c, selected: !c.selected } : c))
    );
  };

  const selectedCount = suggestedCases.filter((c) => c.selected).length;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight flex items-center gap-2">
          <Camera className="h-7 w-7 text-primary" /> Image to Test Cases
        </h1>
        <p className="text-muted-foreground mt-1">
          Upload a screenshot and let AI suggest test cases for the detected UI elements.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Left: Upload + Config */}
        <div className="space-y-4">
          <Card>
            <CardContent className="pt-6 space-y-4">
              <ImageDropzone images={images} onImagesChange={setImages} />
              <ModelPicker value={model} onChange={setModel} visionOnly />
              <Button onClick={handleAnalyze} className="w-full" disabled={isAnalyzing || images.length === 0}>
                {isAnalyzing ? (
                  <>
                    <Sparkles className="mr-2 h-4 w-4 animate-spin" /> Analyzing...
                  </>
                ) : (
                  <>
                    <Sparkles className="mr-2 h-4 w-4" /> Analyze Screenshot
                  </>
                )}
              </Button>
            </CardContent>
          </Card>

          {/* Detected Elements */}
          {detectedElements.length > 0 && (
            <Card>
              <CardContent className="pt-6 space-y-3">
                <h3 className="text-sm font-semibold">Detected UI Elements</h3>
                <div className="space-y-2">
                  {detectedElements.map((el, i) => (
                    <div key={i} className="flex items-center gap-2 text-sm">
                      <div className="h-2 w-2 rounded-full bg-primary" />
                      {el}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          )}
        </div>

        {/* Right: Suggested Cases */}
        <div className="space-y-4">
          {suggestedCases.length > 0 && (
            <>
              <div className="flex items-center justify-between">
                <h3 className="text-lg font-semibold">Suggested Test Cases</h3>
                <span className="text-sm text-muted-foreground">{selectedCount} selected</span>
              </div>
              <div className="space-y-2">
                {suggestedCases.map((tc, i) => (
                  <Card
                    key={i}
                    className={`cursor-pointer transition-all ${tc.selected ? "border-primary/40 bg-primary/5" : "opacity-70"}`}
                    onClick={() => toggleCase(i)}
                  >
                    <CardContent className="py-3 flex items-start gap-3">
                      {tc.selected ? (
                        <CheckSquare className="h-5 w-5 text-primary shrink-0 mt-0.5" />
                      ) : (
                        <Square className="h-5 w-5 text-muted-foreground shrink-0 mt-0.5" />
                      )}
                      <div className="flex-1">
                        <div className="flex items-center justify-between">
                          <span className="font-medium text-sm">{tc.title}</span>
                          <StatusBadge status={tc.priority} />
                        </div>
                        <p className="text-xs text-muted-foreground mt-1">{tc.description}</p>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
              <Button
                className="w-full"
                disabled={selectedCount === 0}
                onClick={() => toast.success(`${selectedCount} test cases saved!`)}
              >
                <Save className="mr-2 h-4 w-4" /> Save {selectedCount} Cases to Plan
              </Button>
            </>
          )}
          {suggestedCases.length === 0 && !isAnalyzing && (
            <Card>
              <CardContent className="py-12 text-center text-muted-foreground">
                Upload a screenshot and click Analyze to get AI-suggested test cases.
              </CardContent>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
