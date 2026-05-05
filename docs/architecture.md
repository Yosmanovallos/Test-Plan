# System Architecture

This document describes the architecture of the AI-Powered Test Management System using the C4 model approach.

## Context Diagram
The system acts as a central hub for the User to manage their testing lifecycle while interacting with external AI Providers for generation and enrichment of test artifacts.

```mermaid
C4Context
  Person(user, "QA Engineer", "Manages projects, test plans, and test cases.")
  System(tms, "Test Management System", "Stores, organizes, and tracks test executions and AI-generated test plans.")
  
  System_Ext(openai, "OpenAI", "External AI Provider")
  System_Ext(anthropic, "Anthropic", "External AI Provider")
  System_Ext(gemini, "Google Gemini", "External AI Provider")
  System_Ext(ollama, "Ollama", "Local AI Provider")

  Rel(user, tms, "Manages tests & executions", "HTTPS")
  Rel(tms, openai, "Generates tests", "HTTPS")
  Rel(tms, anthropic, "Generates tests", "HTTPS")
  Rel(tms, gemini, "Generates tests", "HTTPS")
  Rel(tms, ollama, "Generates tests", "Local Network")
```

## Container Diagram
```mermaid
C4Container
  Person(user, "QA Engineer", "Uses the system")
  
  Container_Boundary(tms, "Test Management System") {
    Container(spa, "Single Page App", "Next.js 14, React", "Provides the user interface.")
    Container(api, "API Application", "FastAPI, Python", "Handles business logic, AI orchestration, and database access.")
    ContainerDb(db, "Database", "PostgreSQL 16", "Stores relational data and vector embeddings.")
    Container(storage, "File Storage", "Local File System", "Stores uploaded evidence and images.")
  }

  Rel(user, spa, "Visits", "HTTPS")
  Rel(spa, api, "Makes API calls", "JSON/HTTPS")
  Rel(api, db, "Reads/Writes", "SQL/TCP")
  Rel(api, storage, "Reads/Writes Files", "Local IO")
```

## Component Diagram (Backend API)
```mermaid
C4Component
  Container_Boundary(api, "API Application") {
    Component(router, "API Routers", "FastAPI", "Defines endpoints and handles HTTP requests.")
    Component(service, "Services", "Python", "Contains core business logic.")
    Component(ai_client, "AI Client Gateway", "LiteLLM", "Unified gateway for all AI interactions.")
    Component(repository, "Repositories", "SQLAlchemy", "Handles database operations.")
  }

  Rel(router, service, "Uses")
  Rel(service, repository, "Reads from/Writes to")
  Rel(service, ai_client, "Delegates AI tasks")
```
