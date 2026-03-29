from src.graph import build_graph
from src.ingestion.loader import load_documents
from src.ingestion.chunker import chunk_documents
from src.ingestion.indexer import create_vectorstore


def main():
    docs = load_documents()
    chunks = chunk_documents(docs)
    vs = create_vectorstore(chunks)

    graph = build_graph()

    while True:
        q = input("\nAsk: ")
        if q == "exit":
            break

        result = graph.invoke({"question": q, "vectorstore": vs})

        print("\nFinal Answer:\n", result.get("answer"))


if __name__ == "__main__":
    main()
