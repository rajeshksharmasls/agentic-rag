class RouteQuery(BaseModel):
    route: str  # tier0 | tier1 | tier2


def router_node(state):
    q = state["question"]

    prompt = f"""
    Classify query:

    tier0 → simple, LLM only
    tier1 → basic retrieval
    tier2 → complex multi-hop reasoning

    Query: {q}
    """

    result = llm.with_structured_output(RouteQuery).invoke(prompt)

    return {"route": result.route}

    return {"route": result.route}
