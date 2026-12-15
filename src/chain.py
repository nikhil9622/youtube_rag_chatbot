from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
)

from langchain_core.output_parsers import StrOutputParser

from src.retrieval import format_docs
from src.prompts import PROMPT


def create_rag_chain(retriever, llm):

    # Retrieve documents and format them into context
    context_chain = retriever | RunnableLambda(format_docs)

    # Prepare context and preserve the original question
    parallel_chain = RunnableParallel(
        {"context": context_chain, "question": RunnablePassthrough()}
    )

    # Complete RAG pipeline
    main_chain = parallel_chain | PROMPT | llm | StrOutputParser()

    return main_chain
