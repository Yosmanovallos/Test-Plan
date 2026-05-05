from typing import Dict, Any, Optional
from app.ai.client import AIClient
from app.ai.skills.prompt_loader import load_prompt
from app.ai.skills.structure_validator import validate_structure, StructureValidationException
from app.schemas.test_case import TestCaseCreate

async def enrich_test_case(
    client: AIClient,
    model_config: Dict[str, Any],
    test_plan_context: str,
    requirement: str,
    thin_test_case: Optional[str] = None
) -> TestCaseCreate:
    """
    Enriches a thin test case into a detailed, structured test case.
    """
    prompt = load_prompt(
        "test_case_v1.jinja",
        test_plan_context=test_plan_context,
        requirement=requirement,
        thin_test_case=thin_test_case
    )
    
    messages = [{"role": "user", "content": prompt}]
    
    response = await client.chat(messages=messages, model_config=model_config)
    
    return validate_structure(response.content, TestCaseCreate)
