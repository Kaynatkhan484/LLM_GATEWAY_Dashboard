from typing import Literal

TASK_KEYWORDS = {
    "code": ["code", "fix", "bug", "function", "script", "implement", "refactor", "debug"],
    "summarize": ["summarize", "shorten", "summary", "tl;dr", "short", "brief"],
    "chat": ["explain", "what is", "who", "how", "why", "tell me", "conversation", "chat"],
    "classification": ["classify", "sentiment", "label", "categorize", "category"]
}

def classify_task(prompt: str) -> Literal["code", "summarize", "chat", "classification", "default"]:
    p = prompt.lower()

    for task, kws in TASK_KEYWORDS.items():
        for kw in kws:
            if kw in p:
                return task

    if len(p.split()) < 10:
        return "chat"

    return "default"
