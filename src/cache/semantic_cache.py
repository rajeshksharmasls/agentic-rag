import faiss
import numpy as np
from langchain_openai import OpenAIEmbeddings


class SemanticCache:
    def __init__(self, threshold=0.92):
        self.embedder = OpenAIEmbeddings()
        self.index = faiss.IndexFlatIP(1536)
        self.texts = []
        self.answers = []
        self.threshold = threshold

    def _embed(self, text):
        vec = np.array(self.embedder.embed_query(text)).astype("float32")
        norm = np.linalg.norm(vec)
        return vec / norm if norm > 0 else vec

    def lookup(self, query):
        if len(self.texts) == 0:
            return None

        q_vec = self._embed(query).reshape(1, -1)
        scores, idx = self.index.search(q_vec, 1)

        if scores[0][0] >= self.threshold:
            return self.answers[idx[0][0]]

        return None

    def add(self, query, answer):
        vec = self._embed(query).reshape(1, -1)
        self.index.add(vec)
        self.texts.append(query)
        self.answers.append(answer)
