import json
import subprocess
from typing import Dict, Any

try:
    from ollama import Ollama
    _ollama_available = True
except Exception:
    _ollama_available = False


def generate_with_ollama(model: str, prompt: str, max_tokens: int = 512) -> Dict[str, Any]:
    # 1️⃣ Try Python client first
    if _ollama_available:
        try:
            client = Ollama()
            out = client.generate(model=model, prompt=prompt, max_tokens=max_tokens)
            return {"text": out}
        except Exception:
            pass

    # 2️⃣ Fallback: use CLI correctly (no --prompt)
    try:
        cmd = ["ollama", "run", model]

        completed = subprocess.run(
            cmd,
            input=prompt,        # pass prompt via stdin
            capture_output=True,
            text=True,
            timeout=60
        )

        if completed.returncode != 0:
            raise RuntimeError(completed.stderr or "ollama CLI error")

        output = completed.stdout.strip()
        return {"text": output}

    except Exception as e:
        return {"text": f"[OLLAMA ERROR] {str(e)}"}
