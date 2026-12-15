# YouTube RAG Chatbot

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about YouTube videos and receive answers grounded in the video's transcript.

Built using **Python, LangChain, Hugging Face Sentence Transformers, FAISS, and Google Gemini**.

**GitHub Repository:** https://github.com/nikhil9622/youtube_rag_chatbot

---

## Overview

This project converts a YouTube video transcript into a searchable knowledge base using vector embeddings and semantic retrieval.

When a user asks a question, the system retrieves the most relevant transcript chunks and passes them as context to a Large Language Model (LLM). The model generates an answer based on the retrieved information.

The application uses LangChain Expression Language (LCEL) to connect the retrieval and generation components into a single pipeline.

## Features

- **YouTube Transcript Extraction:** Extracts video transcripts using the YouTube Transcript API.
- **Text Chunking:** Splits transcripts into smaller, overlapping chunks using RecursiveCharacterTextSplitter.
- **Local Embeddings:** Generates vector embeddings using the Hugging Face `all-MiniLM-L6-v2` model.
- **Vector Database:** Stores and searches embeddings using FAISS.
- **Semantic Retrieval:** Retrieves the four most relevant transcript chunks for a question.
- **LLM Integration:** Uses Google Gemini to generate context-aware answers.
- **LCEL Pipeline:** Connects retrieval, prompt construction, model invocation, and output parsing.
- **Grounded Responses:** Instructs the model to answer using retrieved transcript context rather than inventing information.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG application framework |
| LangChain LCEL | Pipeline orchestration |
| YouTube Transcript API | Transcript extraction |
| Hugging Face | Local embedding generation |
| Sentence Transformers | Text embedding model |
| FAISS | Vector storage and similarity search |
| Google Gemini | Answer generation |
| python-dotenv | Environment variable management |

## Architecture

```text
YouTube Video
      |
      v
YouTube Transcript API
      |
      v
Transcript Extraction
      |
      v
Recursive Character Text Splitter
      |
      v
Hugging Face Embeddings
      |
      v
FAISS Vector Store
      |
      v
Retriever (Top 4 Chunks)
      |
      v
RunnableLambda + RunnableParallel
      |
      v
Prompt Template
      |
      v
Google Gemini LLM
      |
      v
StrOutputParser
      |
      v
Final Answer
```

## Project Structure

```text
youtube_rag_chatbot/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
│
└── src/
    ├── __init__.py
    ├── transcript.py
    ├── indexing.py
    ├── retrieval.py
    ├── prompts.py
    ├── llm.py
    └── chain.py
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point and pipeline execution |
| `transcript.py` | YouTube transcript extraction |
| `indexing.py` | Text splitting, embeddings, and FAISS indexing |
| `retrieval.py` | Document retrieval and context formatting |
| `prompts.py` | RAG prompt template |
| `llm.py` | Gemini model initialization |
| `chain.py` | Complete LCEL RAG pipeline |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nikhil9622/youtube_rag_chatbot.git

cd youtube_rag_chatbot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Do not upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
python main.py
```

The first run downloads the Hugging Face embedding model if it is not already cached locally.

## Configuration

You can customize the YouTube video by changing the video ID in `main.py`:

```python
VIDEO_ID = "Gfr50f6ZBvo"
```

The current text-splitting configuration is:

```python
chunk_size = 800
chunk_overlap = 150
```

The retriever uses similarity search with four retrieved documents:

```python
search_kwargs={"k": 4}
```

## LCEL Components

The project uses the following LangChain Runnable components:

- **RunnableLambda:** Wraps the document-formatting function as a Runnable.
- **RunnablePassthrough:** Passes the original user question through the pipeline.
- **RunnableParallel:** Processes the retrieval context and original question in parallel.
- **StrOutputParser:** Converts the model response into a plain text string.

These components are connected using the LCEL pipe operator (`|`) to create the complete RAG pipeline.

## Future Improvements

- Add a Streamlit or web-based chat interface.
- Support multiple YouTube video transcripts.
- Persist FAISS indexes to avoid rebuilding them on every execution.
- Add conversation history and follow-up questions.
- Implement source attribution for retrieved transcript chunks.
- Add evaluation metrics to measure retrieval and answer quality.

## Author

**Nikhil Chandan**

- GitHub: https://github.com/nikhil9622
- LinkedIn: https://www.linkedin.com/in/nikhil-chandan-belide-7b2535253
- Portfolio: https://belide-nikhil.netlify.app

---

If you find this project useful, consider giving the repository a star.
