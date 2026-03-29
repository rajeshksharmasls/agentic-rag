from pydantic import BaseModel
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def self_rag_check(state):
    answer = state["answer"]
    docs = state["documents"]
    question = state["question"]

    context = "\n".join([str(d) for d in docs])

    prompt = f"""
    Question: {question}
    Answer: {answer}
    Context: {context}

    1. Is answer grounded? (yes/no)
    2. Is answer complete? (yes/no)
    """

    response = llm.invoke(prompt).content.lower()

    retry = "no" in response

    return {"retry": retry}
