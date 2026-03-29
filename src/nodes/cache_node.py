from src.cache.semantic_cache import SemanticCache

cache = SemanticCache()


def check_cache(state):
    cached = cache.lookup(state["question"])
    if cached:
        return {"cached": True, "answer": cached}
    return {"cached": False}


def update_cache(state):
    cache.add(state["question"], state["answer"])
    return {}
