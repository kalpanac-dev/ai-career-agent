## LLM Usage Tracking and Cost Estimation

The AI Career Agent includes provider-independent LLM usage tracking and performance monitoring.

### Usage Tracking

- Input and output token consumption
- Thinking token consumption
- Cached input tokens
- Tool usage tokens
- Total reported token consumption
- Provider and model identification

### Performance Monitoring

- High-resolution latency measurement using `time.perf_counter()`
- Successful-operation latency includes retry attempts and backoff delays
- Application-level logging of usage, latency and estimated cost

### Cost Estimation

- Configurable model-specific pricing
- Decimal-based monetary calculations
- Cached input token discounts
- Thinking token cost calculation
- Graceful handling of missing usage metadata and pricing

Cost estimates are unavailable when required pricing or usage information is missing. Current estimates support simple text-token pricing and do not represent complete provider billing.

### Provider-Independent Architecture

All LLM providers implement a common `LLMProvider` interface and return a standardized `LLMResponse` object containing generated content and usage metadata.

This architecture allows additional providers to be integrated with minimal changes to the business logic.

### Pricing Configuration

Configure the following environment variables using applicable model pricing:

```env
GEMINI_INPUT_PRICE_PER_MILLION=
GEMINI_OUTPUT_PRICE_PER_MILLION=
GEMINI_CACHED_INPUT_PRICE_PER_MILLION=
```

### Automated Testing

The project includes 32 automated test cases covering:

- Job analysis and input validation
- Structured response validation
- Retry mechanisms and exponential backoff
- Provider error handling
- Token usage extraction
- Cost estimation and caching discounts
- Missing metadata and pricing
- Deterministic latency measurement

Run the test suite:

```bash
python -m pytest -v
```

Tests use mocked LLM responses and do not require live API requests.