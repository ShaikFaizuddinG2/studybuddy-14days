import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.kb import get_retriever
from llm import llm


# RAG Prompt
RAG_PROMPT = ChatPromptTemplate.from_template("""
You are StudyBuddy, an AI learning assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. If the answer is not present in the context, respond exactly:
   I don't know
3. Do not make up facts or sources.
4. Keep answers clear and student-friendly.

Context:
{context}

Question:
{question}

Answer:
""")


def rag_chain(question, k=4):

    # Retrieve relevant documents
    retriever = get_retriever(
        search_type="similarity",
        k=k
    )

    documents = retriever.invoke(question)

    # Prepare context with source information
    context_parts = []

    for doc in documents:

        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page", "Unknown page")

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

    context = "\n\n".join(context_parts)

    # Generate answer
    chain = RAG_PROMPT | llm | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return {
        "answer": answer,
        "sources": documents
    }