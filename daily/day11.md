# Day 11 – StudyBuddy v0.2: RAG Pipeline

## Objective
Build a Retrieval-Augmented Generation (RAG) pipeline that answers questions using personal study notes and provides source references.

## Tasks Completed

1. Implemented `rag_chain` using LangChain.
2. Connected ChromaDB vector retrieval with the LLM.
3. Retrieved relevant document chunks using similarity search.
4. Generated answers using retrieved context.
5. Added source filenames and page numbers to retrieved results.
6. Integrated an **Ask My Notes** feature into the Streamlit application.
7. Added an expandable Sources section to display document references.

## Testing

Tested the RAG pipeline with:

- 5 questions whose answers were available in the study notes.
- 2 questions whose answers were not available in the study notes.

Verified that:
- Relevant questions received context-based answers.
- Unanswerable questions returned "I don't know".
- Retrieved sources displayed document names and page numbers.

## Technologies Used

- Python
- LangChain
- ChromaDB
- Gemini
- Streamlit
- Retrieval-Augmented Generation (RAG)

## Project Update

**StudyBuddy v0.2**

Added an Ask My Notes mode, allowing students to ask questions about their study materials and view the sources used to generate answers.

## Outcome

Successfully implemented and tested a document-based question-answering system with source references and integrated it into StudyBuddy.