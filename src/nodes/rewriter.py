from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def rewrite_query(state):
    question = state["question"]

    new_q = llm.invoke(f"Rewrite this query better:\n{question}")

    return {"question": new_q.content}
