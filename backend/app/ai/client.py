import time
import json
from typing import List, Dict, Any, Optional
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from litellm import acompletion
from litellm.exceptions import RateLimitError, APIConnectionError, Timeout

from app.core.config import settings
from app.models.ai import AIGenerationLog
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import ai_generation_log_repo
from app.schemas.ai import AIGenerationLogCreate

class AIProviderException(Exception):
    """Raised when the AI provider fails after retries."""
    pass

class AIResponse:
    def __init__(self, content: str, raw: Any, tokens_in: int, tokens_out: int, cost_usd: float, latency_ms: int, model: str):
        self.content = content
        self.raw = raw
        self.tokens_in = tokens_in
        self.tokens_out = tokens_out
        self.cost_usd = cost_usd
        self.latency_ms = latency_ms
        self.model = model

class AIClient:
    def __init__(self, db: AsyncSession, user_id: str):
        self.db = db
        self.user_id = user_id
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((RateLimitError, APIConnectionError, Timeout))
    )
    async def _execute_completion(self, model: str, messages: List[Dict[str, Any]], response_format: Optional[type] = None, **kwargs) -> Any:
        try:
            # Set keys dynamically from settings
            kwargs["api_key"] = getattr(settings, f"{model.split('/')[0].upper()}_API_KEY", None)
            
            if response_format:
                # Use litellm structured output support if format is a Pydantic class
                kwargs["response_format"] = response_format
                
            response = await acompletion(
                model=model,
                messages=messages,
                **kwargs
            )
            return response
        except Exception as e:
            raise AIProviderException(f"AI Provider error: {str(e)}") from e

    async def chat(self, messages: List[Dict[str, Any]], model_config: Dict[str, Any], response_format: Optional[type] = None) -> AIResponse:
        start_time = time.time()
        model_name = model_config.get("model_name", "openai/gpt-4o")
        
        response = await self._execute_completion(model=model_name, messages=messages, response_format=response_format)
        
        latency_ms = int((time.time() - start_time) * 1000)
        
        content = response.choices[0].message.content
        tokens_in = response.usage.prompt_tokens if response.usage else 0
        tokens_out = response.usage.completion_tokens if response.usage else 0
        
        # Calculate cost (LiteLLM sometimes provides this, otherwise default 0)
        cost_usd = getattr(response, '_hidden_params', {}).get('response_cost', 0.0) or 0.0
        
        ai_response = AIResponse(
            content=content,
            raw=response,
            tokens_in=tokens_in,
            tokens_out=tokens_out,
            cost_usd=cost_usd,
            latency_ms=latency_ms,
            model=model_name
        )
        
        await self._log_interaction(messages, ai_response)
        return ai_response

    async def chat_with_vision(self, messages: List[Dict[str, Any]], images: List[str], model_config: Dict[str, Any]) -> AIResponse:
        """
        images: list of base64 encoded images or URLs
        """
        # Format messages for vision
        vision_messages = []
        for msg in messages:
            if msg["role"] == "user":
                content = [{"type": "text", "text": msg["text"]}] if isinstance(msg.get("text"), str) else msg.get("content", [])
                if isinstance(content, str):
                    content = [{"type": "text", "text": content}]
                    
                for img in images:
                    content.append({
                        "type": "image_url",
                        "image_url": {"url": img if img.startswith("http") else f"data:image/jpeg;base64,{img}"}
                    })
                vision_messages.append({"role": "user", "content": content})
            else:
                vision_messages.append(msg)
                
        return await self.chat(messages=vision_messages, model_config=model_config)

    async def _log_interaction(self, messages: List[Dict[str, Any]], response: AIResponse) -> None:
        try:
            import uuid
            from app.models.enums import EntityType
            
            provider = response.model.split("/")[0] if "/" in response.model else "unknown"
            
            log_in = AIGenerationLogCreate(
                user_id=uuid.UUID(self.user_id),
                entity_type=EntityType.PROJECT, # Placeholder, in a real app this would be specific
                model_provider=provider,
                model_name=response.model,
                prompt_input=json.dumps(messages),
                raw_output=response.content,
                tokens_input=response.tokens_in,
                tokens_output=response.tokens_out,
                cost_usd=response.cost_usd,
                latency_ms=response.latency_ms,
                status="success"
            )
            await ai_generation_log_repo.create(self.db, obj_in=log_in)
        except Exception as e:
            # We don't want logging failures to break the main flow
            print(f"Failed to log AI interaction: {e}")
