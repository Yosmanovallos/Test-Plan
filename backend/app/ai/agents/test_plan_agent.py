from typing import Dict, Any, List, Optional
from app.ai.client import AIClient
from app.ai.agents.base import BaseAgent
from app.schemas.test_plan import TestPlanCreate
from app.ai.skills.prompt_loader import load_prompt
from app.ai.skills.extract_from_image import extract_from_image

class TestPlanAgent(BaseAgent[TestPlanCreate]):
    def __init__(self, client: AIClient, model_config: Dict[str, Any]):
        super().__init__(client, model_config, TestPlanCreate)

    async def generate_draft(self, project_id: str, project_context: str, description: str, images: Optional[List[str]] = None, reference_plan: Optional[str] = None) -> TestPlanCreate:
        """
        Generates a draft Test Plan based on provided context and optionally extracted images.
        """
        extracted_image_data = None
        
        if images and len(images) > 0:
            extracted_image_data = await extract_from_image(self.client, images, self.model_config)
            
        prompt = load_prompt(
            "test_plan_v1.jinja",
            project_id=project_id,
            project_context=project_context,
            description=description,
            extracted_image_data=extracted_image_data,
            reference_plan=reference_plan
        )
        
        messages = [{"role": "user", "content": prompt}]
        return await self.execute_with_self_correction(messages)
