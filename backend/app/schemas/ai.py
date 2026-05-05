from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import EntityType
import uuid

class AIGenerationLogBase(BaseSchema):
    entity_type: EntityType
    entity_id: Optional[uuid.UUID] = None
    model_provider: str
    model_name: str
    prompt_template: Optional[str] = None
    prompt_input: str
    raw_output: Optional[str] = None
    tokens_input: Optional[int] = None
    tokens_output: Optional[int] = None
    cost_usd: Optional[float] = None
    latency_ms: Optional[int] = None
    status: str
    error: Optional[str] = None

class AIGenerationLogCreate(AIGenerationLogBase):
    user_id: uuid.UUID

class AIGenerationLogRead(AIGenerationLogBase, UUIDSchema, TimestampSchema):
    user_id: uuid.UUID

class AIModelConfigBase(BaseSchema):
    provider: str
    model_name: str
    display_name: str
    is_default: bool = False
    api_key_encrypted: Optional[str] = None
    base_url: Optional[str] = None
    temperature: float = 0.7
    max_tokens: Optional[int] = None
    supports_vision: bool = False
    is_free: bool = False

class AIModelConfigCreate(AIModelConfigBase):
    user_id: uuid.UUID

class AIModelConfigUpdate(BaseSchema):
    display_name: Optional[str] = None
    is_default: Optional[bool] = None
    api_key_encrypted: Optional[str] = None
    base_url: Optional[str] = None
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None
    supports_vision: Optional[bool] = None
    is_free: Optional[bool] = None

class AIModelConfigRead(AIModelConfigBase, UUIDSchema, TimestampSchema):
    user_id: uuid.UUID
