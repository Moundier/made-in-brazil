from fastapi import FastAPI
from core.config import settings
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from api.v1.controllers import ollama_controller 

app = FastAPI(title=settings.app_name)
app.include_router(ollama_controller.router)

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.app_name}"}

@app.get("/favicon.ico")
async def favicon(): 
    return FileResponse("assets/favicon.ico")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

