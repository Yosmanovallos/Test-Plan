# AI Integration Architecture

## Unified Gateway (LiteLLM)
All interactions with AI models are routed through a single gateway powered by [LiteLLM](https://github.com/BerriAI/litellm). This abstracts away the provider-specific SDKs and allows us to use a standardized API for OpenAI, Anthropic, Google Gemini, Groq, and local Ollama instances.

### Location
The central client is located at `backend/app/ai/client.py`. **Under no circumstances should external AI providers be called directly from other parts of the application.**

## Model Selection
The system supports both free (local/rate-limited) and paid models. 
- Models are cataloged in `backend/app/ai/providers.py`.
- The user can select their preferred model via the UI when initiating an AI task.
- Fallback mechanisms can be configured via LiteLLM if a preferred model fails.

## Prompts Versioning & Management
Prompts are treated as code and stored in `backend/app/ai/prompts/`.
- `test_plan.py`: Templates for generating full test plans based on context.
- `test_case.py`: Templates for creating or enriching single test cases.
- `image_analysis.py`: Templates specifically tuned for vision models to extract requirements or steps from screenshots.

## Image Input Flow
1. **Upload**: User uploads an image via the Next.js frontend.
2. **Storage**: The backend receives the image and temporarily stores it via the `StorageService`.
3. **Processing**: If an AI task involves the image, the image is converted to a base64 string or a public URL (depending on the provider requirements).
4. **AI Client**: The image and prompt are sent via the LiteLLM gateway to a vision-capable model (e.g., `gpt-4o`, `claude-3-opus`, `gemini-1.5-pro`).
5. **Extraction**: The `extract_from_image.py` skill parses the response into structured test cases using standard function calling or JSON mode.
