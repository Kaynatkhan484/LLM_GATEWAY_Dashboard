from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.inference import router as inference_router
from app.routes.models import router as models_router  # new router for listing models

app = FastAPI(title="LLM Gateway API")

# Allow CORS from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(inference_router, prefix="/api/infer")
app.include_router(models_router, prefix="/api/models")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
