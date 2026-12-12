# Provider Comparison
- Gemini used the Google SDK and `GEMINI_MODEL`, while OpenRouter used the OpenAI-compatible SDK and `OPENROUTER_MODEL`.
- Gemini took 28,113 ms and returned 30 input / 35 output tokens, while OpenRouter took 1,496 ms and returned 49 input / 80 output tokens.
- Gemini answered in two lines with a reference to checking the statement or support, while OpenRouter gave one line focused on interest-rate resets and fees.

An `askLLM()` wrapper matters because it gives application code one consistent interface despite provider-specific SDKs, models, and response formats.
