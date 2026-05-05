from typing import Dict, Any, Optional
from app.ai.client import AIClient
from app.ai.agents.base import BaseAgent
from app.schemas.test_case import TestCaseCreate
from app.ai.skills.prompt_loader import load_prompt

class TestCaseAgent(BaseAgent[TestCaseCreate]):
    def __init__(self, client: AIClient, model_config: Dict[str, Any]):
        super().__init__(client, model_config, TestCaseCreate)

    async def generate(self, test_plan_context: str, requirement: str, thin_test_case: Optional[str] = None) -> TestCaseCreate:
        """
        Generates or enriches a specific Test Case.
        """
        prompt = load_prompt(
            "test_case_v1.jinja",
            test_plan_context=test_plan_context,
            requirement=requirement,
            thin_test_case=thin_test_case
        )
        
        messages = [{"role": "user", "content": prompt}]
        return await self.execute_with_self_correction(messages)
