from pydantic import BaseModel
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


class Grade(BaseModel):
    binary_score: str


def grade_documents(state):
    question = state["question"]
    docs = state["documents"]

    relevant_docs = []

    for doc in docs:
        prompt = f"""
        Is this relevant?

        Question: {question}
        Document: {doc.page_content}

        Answer yes or no.
        """

        score = llm.with_structured_output(Grade).invoke(prompt)

        if score.binary_score == "yes":
            relevant_docs.append(doc)

    if not relevant_docs:
        return {"needs_rewrite": True}

    return {"documents": relevant_docs, "needs_rewrite": False}
