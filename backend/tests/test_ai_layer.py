import pytest
from unittest.mock import AsyncMock, MagicMock
from app.ai.client import AIClient, AIResponse
from app.ai.agents.test_plan_agent import TestPlanAgent
from app.schemas.test_plan import TestPlanCreate
from app.ai.skills.structure_validator import StructureValidationException

@pytest.fixture
def mock_client():
    client = MagicMock(spec=AIClient)
    client.chat = AsyncMock()
    client.chat_with_vision = AsyncMock()
    return client

@pytest.mark.asyncio
async def test_test_plan_agent_success(mock_client):
    agent = TestPlanAgent(client=mock_client, model_config={"model_name": "test/model"})
    
    # Mock a successful JSON response
    mock_client.chat.return_value = AIResponse(
        content='{"project_id": "00000000-0000-0000-0000-000000000000", "name": "Test", "description": "Desc", "version": "1.0", "test_cases": []}',
        raw=None,
        tokens_in=10,
        tokens_out=20,
        cost_usd=0.0,
        latency_ms=100,
        model="test/model"
    )
    
    result = await agent.generate_draft(project_id="00000000-0000-0000-0000-000000000000", project_context="Ctx", description="Desc")
    assert isinstance(result, TestPlanCreate)
    assert result.name == "Test"

@pytest.mark.asyncio
async def test_test_plan_agent_self_correction(mock_client):
    agent = TestPlanAgent(client=mock_client, model_config={"model_name": "test/model"})
    
    # First call returns invalid JSON, second call returns valid JSON
    mock_client.chat.side_effect = [
        AIResponse(
            content='Invalid JSON',
            raw=None, tokens_in=10, tokens_out=10, cost_usd=0, latency_ms=100, model="test"
        ),
        AIResponse(
            content='{"project_id": "00000000-0000-0000-0000-000000000000", "name": "Test2", "description": "Desc", "version": "1.0", "test_cases": []}',
            raw=None, tokens_in=10, tokens_out=20, cost_usd=0, latency_ms=100, model="test"
        )
    ]
    
    result = await agent.generate_draft(project_id="00000000-0000-0000-0000-000000000000", project_context="Ctx", description="Desc")
    assert isinstance(result, TestPlanCreate)
    assert result.name == "Test2"
    assert mock_client.chat.call_count == 2
