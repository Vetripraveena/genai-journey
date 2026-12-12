import "dotenv/config";
import { GoogleGenAI } from "@google/genai";
import OpenAI from "openai";

export type Provider = "gemini" | "openrouter";

export interface LLMResult {
  provider: Provider;
  text: string;
  model: string;
  inputTokens: number;
  outputTokens: number;
  ms: number;
}

const gemini = new GoogleGenAI({});   // reads GEMINI_API_KEY
const openai = new OpenAI({
  baseURL: "https://openrouter.ai/api/v1",   // or https://api.groq.com/openai/v1
  apiKey: process.env.OPENROUTER_API_KEY,
});

export async function askLLM(
  provider: Provider,
  prompt: string,
  system = "You are a helpful assistant."
): Promise<LLMResult> {

    const start = Date.now();
    if (provider === "gemini") {
        const res = await gemini.models.generateContent({
            model: process.env.GEMINI_MODEL!,
            contents: prompt,
            config: { systemInstruction: system },
        });
        return {
            provider,
            text: res.text ?? "",
            model: res.modelVersion ?? process.env.GEMINI_MODEL!,
            inputTokens: res.usageMetadata?.promptTokenCount ?? 0,
            outputTokens: res.usageMetadata?.candidatesTokenCount ?? 0,
            ms: Date.now() - start
        }
    }
    const res = await openai.chat.completions.create({
        model: process.env.OPENROUTER_MODEL!,
        messages: [{ 
            role: "user", content: prompt 
        }, { 
            role: "system", content: system 
        }],
    });

    return {
        provider,
        text: res.choices[0].message.content ?? "",
        model: res.model ?? process.env.OPENROUTER_MODEL!,
        inputTokens: res.usage?.prompt_tokens ?? 0,
        outputTokens: res.usage?.completion_tokens ?? 0,
        ms: Date.now() - start
    }

}