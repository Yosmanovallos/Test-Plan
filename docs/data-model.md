# Data Model

Entity-Relationship Diagram representing the core entities of the Test Management System.

```mermaid
erDiagram
    USER {
        uuid id PK
        string email
        string hashed_password
        boolean is_active
        datetime created_at
    }

    PROJECT {
        uuid id PK
        string name
        string description
        datetime created_at
    }

    REQUIREMENT {
        uuid id PK
        uuid project_id FK
        string title
        text description
        string status
    }

    TEST_PLAN {
        uuid id PK
        uuid project_id FK
        string name
        text description
        datetime created_at
    }

    TEST_CASE {
        uuid id PK
        uuid test_plan_id FK
        uuid requirement_id FK
        string title
        text description
        string type "Manual or Automated"
        string status
    }

    TEST_STEP {
        uuid id PK
        uuid test_case_id FK
        int step_order
        text action
        text expected_result
    }

    TEST_SET {
        uuid id PK
        uuid project_id FK
        string name
        text description
    }

    TEST_EXECUTION {
        uuid id PK
        uuid test_set_id FK
        uuid test_case_id FK
        string status "PASS, FAIL, BLOCKED, TODO, EXECUTING"
        datetime executed_at
    }

    EXECUTION_STEP {
        uuid id PK
        uuid test_execution_id FK
        uuid test_step_id FK
        string status
        text actual_result
    }

    DOCUMENT {
        uuid id PK
        uuid project_id FK
        string file_name
        string file_path
        string document_type "Image, Log, Requirement"
    }

    DEFECT {
        uuid id PK
        uuid test_execution_id FK
        string title
        text description
        string status
    }

    AI_GENERATION_LOG {
        uuid id PK
        uuid project_id FK
        string prompt_template
        text raw_response
        string model_used
        int tokens_used
        datetime generated_at
    }

    AI_MODEL_CONFIG {
        uuid id PK
        string provider_name
        string model_name
        boolean is_active
        json additional_settings
    }

    USER ||--o{ PROJECT : manages
    PROJECT ||--o{ REQUIREMENT : contains
    PROJECT ||--o{ TEST_PLAN : contains
    PROJECT ||--o{ TEST_SET : contains
    PROJECT ||--o{ DOCUMENT : owns
    TEST_PLAN ||--o{ TEST_CASE : includes
    REQUIREMENT ||--o{ TEST_CASE : verified_by
    TEST_CASE ||--o{ TEST_STEP : has
    TEST_SET ||--o{ TEST_EXECUTION : executes
    TEST_CASE ||--o{ TEST_EXECUTION : is_executed_in
    TEST_EXECUTION ||--o{ EXECUTION_STEP : records
    TEST_STEP ||--o{ EXECUTION_STEP : maps_to
    TEST_EXECUTION ||--o{ DEFECT : raises
```
