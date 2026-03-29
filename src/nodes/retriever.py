def retrieve(state):
    retriever = state["vectorstore"].as_retriever(search_kwargs={"k": 3})
    docs = retriever.invoke(state["question"])
    return {"documents": docs}
