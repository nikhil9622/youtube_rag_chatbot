def create_retriever(vector_store):

    retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 4}
    )

    return retriever


def format_docs(docs):

    formatted_docs = "\n\n".join(doc.page_content for doc in docs)

    return formatted_docs
