import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()  # reads GEMINI_API_KEY from env

# 1. Which models can this key use?
for m in client.models.list():
    if "flash" in m.name:
        print(m.name)

# 2. First call
model = os.getenv("GEMINI_MODEL")
resp = client.models.generate_content(
    model=model,
    contents="Explain what an LLM is in 3 lines, for a JavaScript developer.",
)
print("\n", resp.text)
print("\nTokens:", resp.usage_metadata)