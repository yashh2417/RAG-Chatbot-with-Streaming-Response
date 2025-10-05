import streamlit as st
from src.retriever import load_retriever, get_doc_count
from src.generator import load_llm, LLM_MODEL
from src.pipeline import setup_rag_chain

st.set_page_config(
    page_title="Amlgo Labs RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Caching 
@st.cache_resource
def cached_load_retriever():
    return load_retriever()

@st.cache_resource
def cached_load_llm():
    return load_llm()

# Sidebar 
with st.sidebar:
    st.header("Controls")
    # clear the chat history button
    if st.button("Clear Chat History"):
        st.session_state.messages = [{"role": "assistant", "content": "How can I help you with your document?"}]
    
    st.header("Information")
    # display llm and doc count
    doc_count = get_doc_count()
    st.markdown(f"**Model:** `{LLM_MODEL}`")
    st.markdown(f"**Indexed Chunks:** `{doc_count}`")

# Main UI
st.title("📄 RAG Chatbot")
st.caption("Answering questions from your documents with streaming and sources.")

# Necessary components
retriever = cached_load_retriever()
llm = cached_load_llm()
rag_chain = setup_rag_chain(retriever, llm)


# Initial chat messege
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "How can I help you with your document?"}]

# Display chat messages 
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if user_prompt := st.chat_input("Ask a question..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    # User message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Assistant response
    with st.chat_message("assistant"):
        # Generate streaming response
        response_stream = rag_chain.stream(user_prompt)
        full_response = st.write_stream(response_stream)

        # Source text Chunks
        with st.expander("📚 Show Sources"):
            source_docs = retriever.get_relevant_documents(user_prompt)
            # Displaying top 2 sources 
            for i, doc in enumerate(source_docs[:2]):
                st.write(f"**Source {i+1}:** {doc.page_content}")
                st.markdown("---")

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})