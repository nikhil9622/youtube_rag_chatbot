from langchain_core.prompts import PromptTemplate


PROMPT = PromptTemplate(
    template="""
You are a helpful assistant answering questions
about a YouTube video transcript.

Answer ONLY using the provided context.
Do not make up information.

If the context does not contain the answer,
say "I don't know based on the provided transcript."

Context:
{context}

Question:
{question}

Answer:
""",
    input_variables=["context", "question"],
)
