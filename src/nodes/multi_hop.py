from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def multi_hop_retrieval(state):
    question = state["question"]
    retriever = state["vectorstore"].as_retriever()

    docs1 = retriever.invoke(question)

    follow_up = llm.invoke(
        f"Generate a follow-up query to expand context:\n{question}"
    ).content

    docs2 = retriever.invoke(follow_up)

    combined = docs1 + docs2

    return {"documents": combined}
