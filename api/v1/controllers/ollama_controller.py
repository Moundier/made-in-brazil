from fastapi import APIRouter, Request, Response, Query
from fastapi.responses import JSONResponse

from ..services.ollama_service import ask_ollama as ask_ollama_service

from typing import Optional

router = APIRouter(prefix="/ollama", tags=["Ollama"])

@router.get(path="/ask")
async def ask_ollama(query: str, ctx: str) -> JSONResponse:
    return await ask_ollama_service(query=query, ctx=ctx)
