import json
from typing import TypeVar, Type, Any
from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)

class StructureValidationException(Exception):
    def __init__(self, message: str, errors: Any):
        super().__init__(message)
        self.errors = errors

def validate_structure(content: str, schema: Type[T]) -> T:
    """
    Attempts to parse a JSON string into a Pydantic model.
    If it fails, raises StructureValidationException with details for self-correction.
    """
    try:
        # Strip codeblocks if present
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
            
        data = json.loads(content.strip())
        return schema(**data)
    except json.JSONDecodeError as e:
        raise StructureValidationException(f"Invalid JSON structure: {str(e)}", errors="JSON Decode Error")
    except ValidationError as e:
        raise StructureValidationException("JSON does not match the required schema", errors=e.errors())
