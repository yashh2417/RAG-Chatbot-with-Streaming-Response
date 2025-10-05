from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.generator import prompt_strict

# RAG chain
def setup_rag_chain(retriever, llm):
    rag_chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough()
        }
        | prompt_strict
        | llm
        | StrOutputParser()
    )
    return rag_chain