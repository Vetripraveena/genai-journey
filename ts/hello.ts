import "dotenv/config";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({}); // reads GEMINI_API_KEY from env

const res = await ai.models.generateContent({
  model: process.env.GEMINI_MODEL!,
  contents: "Explain what an LLM is in 2 lines, for a JavaScript developer.",
});

console.log(res.text);
console.log("Tokens:", res.usageMetadata);