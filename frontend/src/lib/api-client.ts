const API_BASE = "/api/v1";

function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("access_token");
}

async function request<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const token = getToken();
  const headers: Record<string, string> = {
    ...(options.headers as Record<string, string>),
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  // Don't set Content-Type for FormData (browser sets boundary automatically)
  // Also don't override if the caller already specified one (e.g. form-urlencoded for login)
  if (!(options.body instanceof FormData) && !headers["Content-Type"]) {
    headers["Content-Type"] = "application/json";
  }

  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });

  if (res.status === 401) {
    if (typeof window !== "undefined") {
      localStorage.removeItem("access_token");
      window.location.href = "/login";
    }
    throw new Error("Unauthorized");
  }

  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(error.detail || "Request failed");
  }

  return res.json();
}

// Auth
export const api = {
  auth: {
    login: (email: string, password: string) => {
      const formData = new URLSearchParams();
      formData.append("username", email);
      formData.append("password", password);
      return request<{ access_token: string; token_type: string }>(
        "/auth/login",
        {
          method: "POST",
          headers: { "Content-Type": "application/x-www-form-urlencoded" },
          body: formData.toString(),
        }
      );
    },
    me: () => request<{ id: string; email: string }>("/auth/me"),
  },

  // Projects
  projects: {
    list: (skip = 0, limit = 100) =>
      request<import("./types").Project[]>(`/projects/?skip=${skip}&limit=${limit}`),
    get: (id: string) =>
      request<import("./types").Project>(`/projects/${id}`),
    create: (data: { name: string; key: string; description?: string }) =>
      request<import("./types").Project>("/projects/", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Record<string, unknown>) =>
      request<import("./types").Project>(`/projects/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) =>
      request<import("./types").Project>(`/projects/${id}`, { method: "DELETE" }),
  },

  // Test Plans
  testPlans: {
    list: (projectId: string) =>
      request<import("./types").TestPlan[]>(`/test-plans/?project_id=${projectId}`),
    get: (id: string) =>
      request<import("./types").TestPlan>(`/test-plans/${id}`),
    create: (data: Record<string, unknown>) =>
      request<import("./types").TestPlan>("/test-plans/", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Record<string, unknown>) =>
      request<import("./types").TestPlan>(`/test-plans/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) =>
      request<import("./types").TestPlan>(`/test-plans/${id}`, { method: "DELETE" }),
  },

  // Test Cases
  testCases: {
    list: (testPlanId: string) =>
      request<import("./types").TestCase[]>(`/test-cases/?test_plan_id=${testPlanId}`),
    get: (id: string) =>
      request<import("./types").TestCase>(`/test-cases/${id}`),
    create: (data: Record<string, unknown>) =>
      request<import("./types").TestCase>("/test-cases/", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Record<string, unknown>) =>
      request<import("./types").TestCase>(`/test-cases/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) =>
      request<import("./types").TestCase>(`/test-cases/${id}`, { method: "DELETE" }),
  },

  // Executions
  executions: {
    list: (testCaseId: string) =>
      request<import("./types").TestExecution[]>(`/executions/?test_case_id=${testCaseId}`),
    start: (data: Record<string, unknown>) =>
      request<import("./types").TestExecution>("/executions/", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Record<string, unknown>) =>
      request<import("./types").TestExecution>(`/executions/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  },

  // Defects
  defects: {
    list: (executionId: string) =>
      request<import("./types").Defect[]>(`/defects/?test_execution_id=${executionId}`),
    create: (data: Record<string, unknown>) =>
      request<import("./types").Defect>("/defects/", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Record<string, unknown>) =>
      request<import("./types").Defect>(`/defects/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  },

  // Documents
  documents: {
    list: (entityType: string, entityId: string) =>
      request<import("./types").Document[]>(`/documents/?entity_type=${entityType}&entity_id=${entityId}`),
    upload: (formData: FormData) =>
      request<import("./types").Document>("/documents/upload", { method: "POST", body: formData }),
    delete: (id: string) =>
      request<import("./types").Document>(`/documents/${id}`, { method: "DELETE" }),
  },

  // Models
  models: {
    list: () =>
      request<{ models: Record<string, import("./types").AIModel> }>("/models/"),
  },
};
