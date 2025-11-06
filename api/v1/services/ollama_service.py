import json
import httpx

from fastapi import HTTPException, Query
from fastapi.responses import JSONResponse
from requests.exceptions import RequestException

from ..services.rag_service import rag_retrieve

async def ask_ollama(query: str, ctx: str) -> JSONResponse:

    context = await rag_retrieve(query)

    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    payload = {
        "model": "gemma3:4b",
        "messages": [
            {"role": "system", "content": f"Context: {context}"},
            {"role": "user", "content": query},
        ],
        "temperature": 1.0, 
        "top_p": 0.0,
        "stream": False,
    }

    try:
        async with httpx.AsyncClient() as client:
            url = "http://localhost:11434/api/chat"
            timeout = httpx.Timeout(30.0, read=5.0) 
            response = await client.post(
                url=url,
                json=payload,
                headers=headers,
                timeout=timeout,
                
            )
            response.raise_for_status()
            result = response.json()
            return JSONResponse(result)

    except httpx.HTTPStatusError as e:
        return JSONResponse({"detail": e.response.text}, status_code=e.response.status_code)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

