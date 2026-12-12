from llm import ask_llm

system = "You are a support assistant for a bank's lending platform. Be concise and polite."
prompt = "A customer asks: 'Why is my loan EMI higher this month?' Reply in 3 short lines."

for p in ("gemini", "openrouter"):
    try:
        r = ask_llm(p, prompt, system)
    except Exception as e:
        print(f"\n{p} failed: {type(e).__name__}: {e}")
        continue
    print(f"\n=== {r.provider} ({r.model}) | {r.ms} ms | in {r.input_tokens} / out {r.output_tokens} ===")
    print(r.text)