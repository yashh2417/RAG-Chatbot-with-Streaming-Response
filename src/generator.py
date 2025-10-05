from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate

# Prompt Template 
prompt_strict = PromptTemplate.from_template(
    """
    ### INSTRUCTION:
    Answer the question based ONLY on the following context.
    If the context doesn't contain the answer, state that you cannot find the answer.
    Do not add any information that is not in the context.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """
)

# LLM
LLM_MODEL="bagnacan/llama3_instruct"
def load_llm():
    llm = Ollama(model=LLM_MODEL, temperature=0.1)
    return llm
