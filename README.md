## Architecture

The AI Career Agent uses a modular, provider-independent architecture designed for extensibility, maintainability, and testability.

| Component | Responsibility |
|---|---|
| Configuration | Centralized environment variables and model settings |
| Prompts | Reusable system instructions |
| Models | Pydantic schemas and structured output validation |
| Providers | Abstract LLM interface and provider-specific implementations |
| Services | Application business logic |
| Tests | Automated testing using simulated LLM responses |

## Current Features

- Gemini LLM integration
- Structured job description analysis
- Pydantic schema validation
- Provider-independent LLM abstraction
- Constructor-based dependency injection
- Centralized prompt management
- Input validation and exception handling
- Automated unit tests without external API calls

## Running Tests

```bash
python -m pytest -v
```

## Future Enhancements

- OpenAI and additional LLM providers
- Dynamic model selection
- Resume analysis and skill-gap identification
- Retrieval-Augmented Generation (RAG)
- Vector database integration
- AI agent workflows
- LLM evaluation and observability
- REST API and user interface
- Docker and cloud deployment