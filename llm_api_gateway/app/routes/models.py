from fastapi import APIRouter
import subprocess

router = APIRouter(tags=["Models"])

@router.get("/")
async def list_models():
    try:
        output = subprocess.check_output(["ollama", "list"], text=True)
        models = [line.split()[0] for line in output.splitlines()[1:] if line.strip()]
        return {"models": models}
    except Exception as e:
        return {"models": [], "error": str(e)}
