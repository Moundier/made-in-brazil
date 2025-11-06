from pydantic import BaseModel

class Settings(BaseModel):
    app_name: str = "FastAPI Application"

settings = Settings()