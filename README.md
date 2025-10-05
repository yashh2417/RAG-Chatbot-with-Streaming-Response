# RAG Chatbot with Streaming Responses - Amlgo Labs

This is my final RAG Chatbot with streaming response. In this i have used opensource LLM (bagnacan/llama3_instruct) using Ollama, huggingface embeddinbgs (BAAI/bge-small-en-v1.5), Vector database (ChromaDB), Langchain Framework for chain and prompt and streamlit for UI.

---

## Chatbot UI

![Chatbot UI](https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response/blob/main/report/Screenshot%202025-10-05%20at%208.08.57%E2%80%AFAM.png?raw=true)

---

## Project Report Link

This Project Report describe the whole project

link : [project report](https://docs.google.com/document/d/1t1_c54aKO857tXo2z2ev3KH_aSYDjcZ5ztBD0H-o7po/edit?usp=sharing)

## Demo video

This video is just for demonstrate the project

link : [demo video](https://youtu.be/UcKNFpTELX4)

---

## Explaination video

I have Explained complete project in this video.

link : [explaination video](https://youtu.be/PpazpczrJuo)

---

## 🏛️ Project Architecture

 The RAG workflow is as follows:

1.  **Data Ingestion (Jupyter Notebook):** All data preparation is handled within the `notebooks/preprocessing.ipynb` notebook. A user provides a PDF in the `/data` folder. The notebook then loads the document, cleans the text, splits it into chunks, and generates vector embeddings for each chunk using the `bge-small-en-v1.5` model. These embeddings and their corresponding text are stored in a persistent `ChromaDB` vector database in the `/vectordb` folder.

2.  **Retrieval (`src/retriever.py`):** When a user asks a question in the Streamlit app, this module loads the ChromaDB and finds the most semantically similar document chunks to the user's query.

3.  **Generation (`src/generator.py`):** This module defines the prompt template and loads the local LLM (`bagnacan/llama3_instruct`) via Ollama. The prompt is engineered to instruct the model to answer *only* based on the retrieved context, which minimizes hallucinations.

4.  **Pipeline (`src/pipeline.py`):** This script assembles the retriever and generator components into the final RAG chain.

5.  **User Interface (`app.py`):** The main application file that builds the Streamlit UI. It handles user interactions, displays the chat history, calls the RAG chain, and renders the response in a real-time stream.

---

## 🛠️ Tech Stack

-   **LLM:** `bagnacan/llama3_instruct` (using Ollama)
-   **Embedding Model:** `BAAI/bge-small-en-v1.5`
-   **Vector Database:** `ChromaDB`
-   **Core Frameworks:** `LangChain`, `Streamlit`
-   **Key Libraries:** `pypdf`, `sentence-transformers`

---

## ⚙️ How to Run the Project

The project is run in two phases: first, data preparation in the Jupyter Notebook, and second, launching the chatbot application.

### Prerequisites

-   Python 3.10
-   [Ollama](https://ollama.com/) installed and running.
-   Jupyter Notebook or Jupyter Lab installed.

### Phase 1: Data Ingestion (Jupyter Notebook)

This phase creates the vector database from your document. You only need to do this once per document.

1.  **Clone Repository & Install Dependencies:**
    ```bash
    git clone https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response
    pip install -r requirements.txt
    ```

2.  **Add Your Document:** Place your PDF document inside the `/data` directory (e.g., `data/sample_document.pdf`).

3.  **Run the Ingestion Notebook:**
    * Open the `notebooks/preprocessing.ipynb` file in Jupyter.
    * Ensure the file path inside the notebook points to your document.
    * Run the notebook cells sequentially from top to bottom.
    * After successful execution, a new `/vectordb` directory will be created in your project's root folder.

### Phase 2: Running the Chatbot

Once the vector database has been created, you can run the chatbot anytime.

1.  **Start Ollama:** Ensure the Ollama application is running in the background. If you haven't already, pull the required model:
    ```bash
    ollama pull bagnacan/llama3_instruct
    ```

2.  **Launch the Streamlit App:** Open your terminal in the project's root directory and run:
    ```bash
    streamlit run app.py
    ```
    Your web browser should open with the chatbot interface.

---

## 💡 Model Choices Explained

-   **LLM (`bagnacan/llama3_instruct`):** This quantized version of Llama 3 Instruct was chosen for its excellent balance of performance and resource efficiency. It's highly capable of following the strict instructions in the prompt while being light enough to run smoothly on a local machine without a high-end GPU.
-   **Embedding Model (`bge-small-en-v1.5`):** The BGE (BAAI General Embedding) models are top-performers on retrieval benchmarks. `bge-small` is particularly effective as it provides high-quality semantic embeddings with a small footprint, making the ingestion process fast and the semantic search accurate.

---

## 💬 Sample Queries & Output

Here are a few examples of the chatbot answering questions based on a sample document.

**1. First query**

![First query](https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response/blob/main/report/Screenshot%202025-10-05%20at%209.52.32%E2%80%AFAM.png?raw=true)

**Analysis:** Chatbot has provided desired response

**2. second query**

![second query](https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response/blob/main/report/Screenshot%202025-10-05%20at%209.54.04%E2%80%AFAM.png?raw=true)

**Analysis:** Chatbot has provided desired response

**3. Third query**

![Third query](https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response/blob/main/report/Screenshot%202025-10-05%20at%209.55.44%E2%80%AFAM.png?raw=true)

**Analysis:** Chatbot has not provided desired response

**4. Fourth query**

![Fourth Query](https://github.com/yashh2417/RAG-Chatbot-with-Streaming-Response/blob/main/report/Screenshot%202025-10-05%20at%209.57.01%E2%80%AFAM.png?raw=true)

**Analysis:** Chatbot has provided desired response


## BY YASH 
**EMail:** yashh2417@gmail.com

**Linkedin:** [linkedin](https://www.linkedin.com/in/yashh2417?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BUr3BrA4AQ4igtBWvylXlTA%3D%3D)
