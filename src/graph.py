from langgraph.graph import StateGraph, END

from src.nodes.router import router_node
from src.nodes.retriever import retrieve
from src.nodes.multi_hop import multi_hop_retrieval
from src.nodes.grader import grade_documents
from src.nodes.rewriter import rewrite_query
from src.nodes.generator import generate_answer
from src.nodes.fallback import web_search
from src.nodes.self_rag import self_rag_check
from src.nodes.cache_node import check_cache, update_cache


def build_graph():
    workflow = StateGraph(dict)

    workflow.add_node("cache_check", check_cache)
    workflow.add_node("router", router_node)
    workflow.add_node("retrieve", retrieve)
    workflow.add_node("multi_hop", multi_hop_retrieval)
    workflow.add_node("grade", grade_documents)
    workflow.add_node("rewrite", rewrite_query)
    workflow.add_node("generate", generate_answer)
    workflow.add_node("web", web_search)
    workflow.add_node("self_check", self_rag_check)
    workflow.add_node("cache_update", update_cache)

    workflow.set_entry_point("cache_check")

    workflow.add_conditional_edges(
        "cache_check",
        lambda x: "cached" if x.get("cached") else "router",
        {"cached": END, "router": "router"},
    )

    workflow.add_conditional_edges(
        "router",
        lambda x: x["route"],
        {
            "vectorstore": "retrieve",
            "web_search": "web",
            "llm_direct": "generate",
        },
    )

    workflow.add_edge("retrieve", "multi_hop")
    workflow.add_edge("multi_hop", "grade")

    workflow.add_conditional_edges(
        "grade", lambda x: "rewrite" if x["needs_rewrite"] else "generate"
    )

    workflow.add_edge("rewrite", "retrieve")
    workflow.add_edge("web", "generate")
    workflow.add_edge("generate", "self_check")

    workflow.add_conditional_edges(
        "self_check",
        lambda x: "retry" if x["retry"] else "cache_update",
        {"retry": "rewrite", "cache_update": "cache_update"},
    )

    workflow.add_conditional_edges(
        "router",
        lambda x: x["route"],
        {
            "tier0": "generate",
            "tier1": "retrieve",
            "tier2": "multi_hop",
        },
    )

    workflow.add_edge("cache_update", END)

    return workflow.compile()
