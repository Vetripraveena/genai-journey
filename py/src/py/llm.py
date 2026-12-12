from dataclasses import dataclass
import os
import time
from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import types
from openai import OpenAI

load_dotenv()
Provider = Literal["gemini", "openrouter"]
gemini = genai.Client()  # reads GEMINI_API_KEY
openrouter = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPEN_ROUTER_KEY"],
)



# Provider = Literal["gemini", "openrouter"]

@dataclass
class LLMResult:
    provider: Provider
    model: str          # which model actually answered
    text: str
    input_tokens: int
    output_tokens: int
    ms: int

def ask_llm(provider: Provider, prompt: str,
            system: str = "You are a helpful assistant.") -> LLMResult:
    start = time.perf_counter()

    if provider == "gemini":
        model = os.environ["GEMINI_MODEL"]
        res = gemini.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=system),
        )
        u = res.usage_metadata
        return LLMResult(provider, model, res.text or "",
                         u.prompt_token_count or 0, u.candidates_token_count or 0,
                         int((time.perf_counter() - start) * 1000))

    res = openrouter.chat.completions.create(
        model=os.environ["OPENROUTER_MODEL"],
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
    )
    u = res.usage
    return LLMResult(provider, res.model,              # real model chosen by openrouter/free
                     res.choices[0].message.content or "",
                     u.prompt_tokens if u else 0,
                     u.completion_tokens if u else 0,
                     int((time.perf_counter() - start) * 1000))