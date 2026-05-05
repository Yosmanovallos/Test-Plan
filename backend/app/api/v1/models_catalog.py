from fastapi import APIRouter
from app.ai.providers import PROVIDERS
from app.core.config import settings

router = APIRouter()

@router.get("/")
async def list_models():
    """
    Returns the catalog of AI models, indicating which ones are currently configured.
    """
    catalog = {}
    for model_id, metadata in PROVIDERS.items():
        provider = model_id.split("/")[0].upper()
        # Check if API key is configured (except for local ollama which might not need one)
        has_key = getattr(settings, f"{provider}_API_KEY", None) is not None
        is_configured = has_key or metadata["tier"] == "local"
        
        catalog[model_id] = {
            **metadata,
            "is_configured": is_configured
        }
        
    return {"models": catalog}
