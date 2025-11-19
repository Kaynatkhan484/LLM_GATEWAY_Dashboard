from fastapi import APIRouter
from app.services.model_manager import model_manager
import psutil

router = APIRouter(tags=["Health & Stats"])

@router.get("/health")
def health():
    return {"status": "ok", "service": "LLM Gateway"}


@router.get("/stats/models")
def model_stats():
    return model_manager.get_stats()


@router.get("/stats/system")
def system_stats():
    mem = psutil.virtual_memory()
    cpu = psutil.cpu_percent(interval=0.1)
    return {
        "cpu_percent": cpu,
        "memory": {
            "total": mem.total,
            "used": mem.used,
            "percent": mem.percent
        }
    }
