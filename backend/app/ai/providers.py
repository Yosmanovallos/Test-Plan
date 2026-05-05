from typing import Dict, Any

PROVIDERS: Dict[str, Dict[str, Any]] = {
    "openai/gpt-4o": {
        "tier": "paid",
        "supports_vision": True,
        "display_name": "OpenAI GPT-4o",
        "description": "Powerful multimodal model for complex test planning."
    },
    "anthropic/claude-3-5-sonnet-20240620": {
        "tier": "paid",
        "supports_vision": True,
        "display_name": "Anthropic Claude 3.5 Sonnet",
        "description": "Excellent at structured output and reasoning."
    },
    "google/gemini-1.5-pro": {
        "tier": "paid",
        "supports_vision": True,
        "display_name": "Google Gemini 1.5 Pro",
        "description": "Large context window and strong vision capabilities."
    },
    "groq/llama3-70b-8192": {
        "tier": "free",
        "supports_vision": False,
        "display_name": "Groq Llama 3 70B",
        "description": "Extremely fast generation for text-only tasks."
    },
    "ollama/llama3.2": {
        "tier": "local",
        "supports_vision": False,
        "display_name": "Local Ollama Llama 3.2",
        "description": "Run locally for privacy."
    },
    "ollama/llava": {
        "tier": "local",
        "supports_vision": True,
        "display_name": "Local Ollama LLaVA",
        "description": "Local vision model."
    }
}
