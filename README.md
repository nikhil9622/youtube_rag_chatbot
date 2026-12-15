# YouTube RAG Chatbot

A Streamlit chatbot that retrieves relevant transcript excerpts from a YouTube video and uses an OpenAI model to answer questions grounded in those excerpts.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Edit the provided `.env` file and set:

```text
OPENAI_API_KEY=your-api-key
```

## Run

```powershell
streamlit run main.py
```

Enter a YouTube URL or 11-character video ID, load the video, and ask questions in the chat.

## Project structure

- `main.py` - Streamlit application
- `src/transcript.py` - YouTube URL parsing and transcript extraction
- `src/indexing.py` - Transcript chunking and FAISS indexing
- `src/retrieval.py` - Transcript result formatting
- `src/prompts.py` - Answer prompt
- `src/chain.py` - LangChain RAG answer chain
