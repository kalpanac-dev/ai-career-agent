# AI Career Agent

An AI-powered career analysis application designed to help software engineers analyze job opportunities, identify required skills, and eventually evaluate candidate-job compatibility.

## Current Features

- Gemini LLM integration
- Dynamic job description input
- System instruction-based job analysis
- Structured JSON output integration
- Pydantic schema validation
- Environment-based model configuration
- Basic API error handling

## Technology Stack

- Python
- Google Gemini API
- Pydantic
- python-dotenv
- Git

## Planned Features

- Resume ingestion and analysis
- Embeddings and semantic search
- Retrieval-Augmented Generation (RAG)
- Candidate-job matching
- AI agents and tool calling
- Multi-LLM provider support
- LLM evaluation
- OpenTelemetry and OpenLLMetry observability
- Docker and cloud deployment

## Getting Started

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`.
4. Configure your Gemini API key and model.
5. Run `python src/main.py`.

## Status

Under active development. Live structured-output and edge-case testing is pending due to temporary Gemini API unavailability.