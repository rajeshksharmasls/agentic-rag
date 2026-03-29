from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", streaming=True)


def generate_answer(state):
    context = "\n".join(
        [
            d.page_content if hasattr(d, "page_content") else str(d)
            for d in state["documents"]
        ]
    )

    prompt = f"Answer:\n{context}\n\nQuestion: {state['question']}"

    response = ""
    for chunk in llm.stream(prompt):
        token = chunk.content or ""
        print(token, end="", flush=True)
        response += token

    return {"answer": response}
