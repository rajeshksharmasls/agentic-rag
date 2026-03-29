from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma


def create_vectorstore(chunks):
    return Chroma.from_documents(documents=chunks, embedding=OpenAIEmbeddings())
