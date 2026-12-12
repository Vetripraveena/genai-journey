import * as ask from "./llm";

const system = "you are a helpful AI assistent";
const prompt = "A customer asks: 'Why is my loan EMI higher this month?' Reply in 2 short lines.";

for (const p of ["gemini", "openrouter"] as const) {
  const r = await ask.askLLM(p, prompt, system);
  console.log(`\n=== ${r.provider} | ${r.model} | ${r.ms} ms | in ${r.inputTokens} / out ${r.outputTokens} tokens ===`);
  console.log(r.text);
}