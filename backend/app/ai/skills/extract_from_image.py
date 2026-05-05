from typing import List, Dict, Any
from app.ai.client import AIClient
from app.ai.skills.prompt_loader import load_prompt
from pydantic import BaseModel

class ImageAnalysisResult(BaseModel):
    observations: List[str]
    ui_elements_detected: List[str]
    suggested_test_cases: List[Dict[str, str]]

async def extract_from_image(client: AIClient, images: List[str], model_config: Dict[str, Any]) -> str:
    """
    Uses the AI Client to analyze images and return visual insights.
    We return the raw string content here.
    """
    prompt = load_prompt("image_analysis_v1.jinja")
    
    messages = [
        {"role": "user", "text": prompt}
    ]
    
    response = await client.chat_with_vision(
        messages=messages,
        images=images,
        model_config=model_config
    )
    
    return response.content
