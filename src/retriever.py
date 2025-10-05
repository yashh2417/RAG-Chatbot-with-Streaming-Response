from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceBgeEmbeddings

DB_PATH = "/Users/yash/Library/amlgo_rag_project/vectordb"

# Retriever
def load_retriever():
    embeddings = HuggingFaceBgeEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    vector_db = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)
    return vector_db.as_retriever(search_kwargs={'k': 5})

# document count
def get_doc_count():
    embeddings = HuggingFaceBgeEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    vector_db = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)
    return len(vector_db.get()['ids'])
    