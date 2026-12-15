from dotenv import load_dotenv

from src.transcript import load_transcript
from src.indexing import split_transcript, create_vector_store
from src.retrieval import create_retriever
from src.llm import get_chat_model
from src.chain import create_rag_chain


load_dotenv()


VIDEO_ID = "Gfr50f6ZBvo"


# 1. Load YouTube transcript
transcript = load_transcript(VIDEO_ID)


# 2. Split transcript into chunks
chunks = split_transcript(transcript)


# 3. Create embeddings and FAISS vector store
vector_store = create_vector_store(chunks)


# 4. Create retriever
retriever = create_retriever(vector_store)


# 5. Initialize Gemini model
llm = get_chat_model()


# 6. Create complete RAG chain
rag_chain = create_rag_chain(retriever, llm)


# 7. Ask a question
question = "What is DeepMind?"


# 8. Invoke the complete pipeline
answer = rag_chain.invoke(question)


print("\nAnswer:")
print(answer)
