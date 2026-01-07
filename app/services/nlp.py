import httpx
import os
import asyncio

API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('HF_TOKEN')}"
}

async def summarize(text: str) -> str:
    """
    Calls HuggingFace safely with retries and fallback.
    Never crashes FastAPI if HF is slow or down.
    """

    for _ in range(3):  # retry 3 times
        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    API_URL,
                    headers=HEADERS,
                    json={"inputs": text}
                )

                # HF returns 503 when model is loading
                if response.status_code == 503:
                    await asyncio.sleep(5)
                    continue

                response.raise_for_status()
                data = response.json()

                if isinstance(data, list) and "summary_text" in data[0]:
                    return data[0]["summary_text"]

        except Exception:
            await asyncio.sleep(3)

    # Fallback if HF fails
    return "AI summary temporarily unavailable"
