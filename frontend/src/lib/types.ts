// Domain types matching backend schemas

export interface Project {
  id: string;
  name: string;
  description: string | null;
  key: string;
  status: string;
  owner_id: string;
  created_at: string;
  updated_at: string;
}

export interface TestPlan {
  id: string;
  project_id: string;
  name: string;
  description: string | null;
  version: string;
  status: string;
  ai_generated: boolean;
  ai_model_used: string | null;
  created_at: string;
  updated_at: string;
}

export interface TestCase {
  id: string;
  test_plan_id: string;
  requirement_id: string | null;
  title: string;
  description: string | null;
  preconditions: string | null;
  type: string;
  priority: string;
  status: string;
  ai_generated: boolean;
  created_at: string;
  updated_at: string;
}

export interface TestStep {
  id: string;
  test_case_id: string;
  order: number;
  action: string;
  expected_result: string | null;
  data: string | null;
}

export interface TestExecution {
  id: string;
  test_case_id: string;
  test_set_id: string | null;
  executed_by: string | null;
  status: string;
  started_at: string | null;
  finished_at: string | null;
  environment: string | null;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface Document {
  id: string;
  project_id: string;
  uploaded_by: string;
  related_entity_type: string;
  related_entity_id: string;
  filename: string;
  mime_type: string;
  size: number;
  storage_path: string;
  created_at: string;
  updated_at: string;
}

export interface Defect {
  id: string;
  test_execution_id: string;
  title: string;
  description: string | null;
  severity: string;
  status: string;
  external_url: string | null;
  created_at: string;
  updated_at: string;
}

export interface User {
  id: string;
  email: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface AuthTokens {
  access_token: string;
  token_type: string;
}

export interface AIModel {
  tier: string;
  supports_vision: boolean;
  display_name: string;
  description: string;
  is_configured: boolean;
}
