from fastapi import APIRouter, HTTPException, Request
import time, subprocess
from config.settings import settings
from app.utils.cache import cache_get, cache_set
from app.services.task_classifier import classify_task
from app.services.model_manager import model_manager
import redis

router = APIRouter(tags=["Inference"])

# Redis rate limit
r = redis.Redis.from_url(settings.REDIS_URL)

def rate_limited(ip: str) -> bool:
    key = f"rate:{ip}"
    count = r.incr(key)
    if count == 1:
        r.expire(key, 60)
    return count > settings.RATE_LIMIT_PER_MIN

# Installed models
def get_installed_models():
    try:
        output = subprocess.check_output(["ollama", "list"], text=True)
        return [line.split()[0] for line in output.splitlines()[1:] if line.strip()]
    except Exception:
        return []

# Generate response using Ollama CLI
def generate_with_ollama(model: str, prompt: str, max_tokens: int = 512):
    try:
        cmd = ["ollama", "run", model]
        completed = subprocess.run(
            cmd,
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300  # increase timeout to 5 minutes
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr or "ollama CLI error")
        return {"text": completed.stdout.strip()}
    except Exception as e:
        return {"text": f"[OLLAMA ERROR] {str(e)}"}

@router.post("/")
async def infer(request: Request, body: dict):
    prompt = body.get("prompt")
    model_input = body.get("model", "llama3.1:8b")  # fallback model

    if not prompt:
        raise HTTPException(400, "Prompt is required.")

    ip = request.client.host

    # Rate limiting
    if rate_limited(ip):
        raise HTTPException(429, "Too many requests. Slow down.")

    # Cache check
    cache_key = f"cache:{prompt}:{model_input}"
    cached = cache_get(cache_key)
    if cached:
        return {"cached": True, "response": cached}

    # Classify task
    task_type = classify_task(prompt)

    # Select model dynamically
    selected_model = model_manager.select_model(task_type)
    installed_models = get_installed_models()

    if selected_model not in installed_models:
        model = "llama3.1:8b"  # fallback
    else:
        model = selected_model

    # Override with frontend choice if installed
    if model_input in installed_models:
        model = model_input

    # Generate
    start = time.time()
    try:
        result = generate_with_ollama(model, prompt)
        latency = time.time() - start
        model_manager.record_latency(model, latency)
    except Exception as e:
        model_manager.record_latency(model, 0, error=True)
        raise HTTPException(500, f"Model error: {str(e)}")

    # Cache
    cache_set(cache_key, result)

    return {
        "cached": False,
        "model_used": model,
        "task_type": task_type,
        "latency": latency,
        "response": result
    }
