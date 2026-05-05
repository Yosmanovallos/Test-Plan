import json
from typing import Dict, Any, TypeVar, Type, Generic
from pydantic import BaseModel
from app.ai.client import AIClient
from app.ai.skills.structure_validator import validate_structure, StructureValidationException

T = TypeVar("T", bound=BaseModel)

class BaseAgent(Generic[T]):
    def __init__(self, client: AIClient, model_config: Dict[str, Any], output_schema: Type[T]):
        self.client = client
        self.model_config = model_config
        self.output_schema = output_schema
        self.max_retries = 1

    async def execute_with_self_correction(self, initial_messages: list[Dict[str, Any]]) -> T:
        """
        Executes the AI call and attempts to fix JSON structure issues if they occur.
        """
        messages = list(initial_messages)
        
        for attempt in range(self.max_retries + 1):
            response = await self.client.chat(messages=messages, model_config=self.model_config)
            
            try:
                # Attempt to validate and parse the structure
                parsed_output = validate_structure(response.content, self.output_schema)
                return parsed_output
            except StructureValidationException as e:
                if attempt == self.max_retries:
                    raise Exception(f"Failed to generate valid output after {self.max_retries} retries: {e.errors}") from e
                
                # Append the failure to the message chain for self-correction
                messages.append({"role": "assistant", "content": response.content})
                correction_prompt = (
                    "Your previous response was not valid JSON matching the required schema.\n"
                    f"Error details: {json.dumps(e.errors)}\n"
                    "Please correct the JSON and output ONLY the valid JSON without markdown wrapping or explanation."
                )
                messages.append({"role": "user", "content": correction_prompt})
                
        raise Exception("Unexpected exit from execution loop")
