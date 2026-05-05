import pytest
from httpx import AsyncClient
from app.models.user import User

@pytest.fixture
async def auth_headers(client: AsyncClient, test_user: User):
    response = await client.post(
        "/api/v1/auth/login",
        data={"username": "test@example.com", "password": "password"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200, f"Login failed: {response.text}"
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.mark.asyncio
async def test_e2e_project_plan_execution(client: AsyncClient, auth_headers: dict):
    # 1. Create Project
    response = await client.post(
        "/api/v1/projects/",
        json={"name": "E2E Project", "key": "E2E", "description": "Testing project creation"},
        headers=auth_headers
    )
    assert response.status_code == 201, response.text
    project_id = response.json()["id"]

    # 2. Create Test Plan
    response = await client.post(
        "/api/v1/test-plans/",
        json={
            "project_id": project_id,
            "name": "E2E Plan",
            "description": "Plan generated for E2E",
            "version": "1.0",
            "status": "DRAFT"
        },
        headers=auth_headers
    )
    assert response.status_code == 201, response.text
    plan_id = response.json()["id"]

    # 3. Create Test Case
    response = await client.post(
        "/api/v1/test-cases/",
        json={
            "test_plan_id": plan_id,
            "title": "E2E Case",
            "description": "Case generated for E2E",
            "preconditions": "Login successfully",
            "type": "MANUAL",
            "priority": "HIGH"
        },
        headers=auth_headers
    )
    assert response.status_code == 201, response.text
    case_id = response.json()["id"]

    # 4. Start Execution
    response = await client.post(
        "/api/v1/executions/",
        json={
            "test_case_id": case_id,
            "status": "EXECUTING"
        },
        headers=auth_headers
    )
    assert response.status_code == 201, response.text
    execution_id = response.json()["id"]

    # 5. Finish Execution
    response = await client.put(
        f"/api/v1/executions/{execution_id}",
        json={
            "status": "PASSED"
        },
        headers=auth_headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["status"] == "PASSED"
    assert response.json()["finished_at"] is not None
