import time
import psutil
from typing import Dict, Any
from config.settings import settings

class ModelManager:
    def __init__(self):
        self.registry = dict(settings.DEFAULT_MODELS)
        self.stats: Dict[str, Dict[str, Any]] = {}

        for m in set(self.registry.values()):
            self.stats[m] = {"calls": 0, "total_latency": 0.0, "errors": 0}

    def register_model(self, alias: str, model_name: str):
        self.registry[alias] = model_name
        if model_name not in self.stats:
            self.stats[model_name] = {"calls": 0, "total_latency": 0.0, "errors": 0}

    def select_model(self, task_type: str) -> str:
        return self.registry.get(task_type) or self.registry.get("default")

    def record_latency(self, model: str, latency: float, error: bool = False):
        s = self.stats.setdefault(model, {"calls": 0, "total_latency": 0.0, "errors": 0})
        s["calls"] += 1
        s["total_latency"] += latency
        if error:
            s["errors"] += 1

    def get_stats(self):
        out = {}

        for model, s in self.stats.items():
            calls = s["calls"] or 1
            out[model] = {
                "calls": s["calls"],
                "avg_latency": s["total_latency"] / calls,
                "errors": s["errors"]
            }

        mem = psutil.virtual_memory()
        cpu = psutil.cpu_percent(interval=0.1)
        out["_system"] = {
            "cpu_percent": cpu,
            "mem_total": mem.total,
            "mem_used": mem.used
        }

        return out

model_manager = ModelManager()
