from dotenv import load_dotenv
load_dotenv()
import os
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env'))
import google.genai as genai
import google.genai as genai
import os
import httpx
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env'))

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama2")

async def generate_insight(question: str, sql: str, result: any) -> str:
    prompt = (
        f"You are a professional financial analyst. Given the following question, SQL query, and result, provide a concise, formal, and insightful summary for the user. "+
        f"Clearly state the total amount spent in Indian Rupees (₹). If possible, include a brief comparison to the previous month. Offer one practical, data-driven recommendation to optimize spending in this category. Use a professional and objective tone. "+
        f"Question: {question}. SQL: {sql}. Result: {result}."
    )
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{OLLAMA_BASE_URL}/api/generate",
                json={
                    "model": OLLAMA_MODEL,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=60
            )
            response.raise_for_status()
            data = response.json()
            return data.get("response", "No insight generated.").strip()
    except Exception as e:
        print(f"[Ollama API ERROR] {e}")
        return f"Could not generate insight. Ollama API error: {e}"
