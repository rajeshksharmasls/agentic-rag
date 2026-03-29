from langchain_openai import OpenAIEmbeddings
import numpy as np


def semantic_chunk(docs, max_chunk_size=300):
    embedder = OpenAIEmbeddings()
    chunks = []

    for doc in docs:
        sentences = doc.page_content.split(".")
        current_chunk = []
        current_len = 0

        for sentence in sentences:
            if current_len + len(sentence) < max_chunk_size:
                current_chunk.append(sentence)
                current_len += len(sentence)
            else:
                chunks.append(".".join(current_chunk))
                current_chunk = [sentence]
                current_len = len(sentence)

        if current_chunk:
            chunks.append(".".join(current_chunk))

    return chunks
