# Day 08: Document Loaders & Summarization

## Objective
Build document loading and summarization capabilities in StudyBuddy AI using LangChain. Support PDF, TXT and web content, and implement Stuff and Map-Reduce summarization techniques.

## 1. Document Loaders

Implemented document loading functionality in `studybuddy/loaders.py`.

Supported formats:
- PDF documents
- TXT files
- Web content

Features:
- Extract text from PDF files.
- Read content from text files.
- Fetch and extract text from web pages.
- Store document content along with metadata.
- Load multiple documents from the data directory.

## 2. Summarization Templates

Added three templates to `studybuddy/templates.py`:

- `SUMMARIZE_TEMPLATE`: Generates a complete document summary.
- `MAP_TEMPLATE`: Extracts important information from individual sections.
- `REDUCE_TEMPLATE`: Combines section summaries into one organized summary.

## 3. Stuff Summarization

Stuff summarization sends the document content directly to the language model in a single request.

Implementation:
- Uses `ChatPromptTemplate`.
- Processes document content using the summarization template.
- Generates a clear and organized summary.

Function: `summarize_stuff(text)`

## 4. Map-Reduce Summarization

Map-Reduce handles larger documents by dividing them into smaller chunks.

Workflow:
1. Split document content into chunks.
2. Generate individual summaries using the Map chain.
3. Combine the generated summaries.
4. Use the Reduce chain to create a final organized summary.

Function: `summarize_map_reduce(text)`

## 5. Stuff vs Map-Reduce

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Processing | Entire document | Smaller chunks |
| LLM Calls | Single call | Multiple calls |
| Speed | Faster | Slower |
| Large Documents | Limited by context size | Better suited |
| Output | Direct summary | Combined summary |

## 6. Streamlit Integration

Integrated document summarization into the existing StudyBuddy AI application.

Added:
- Document selection.
- Stuff and Map-Reduce method selection.
- Summarize Document button.
- Loading indicator.
- Summary display.

Existing Chat, Explain and Flashcards features were preserved.

## 7. Testing

Successfully tested:
- Loading three PDF documents.
- Importing summarization templates.
- Stuff summarization.
- Map-Reduce summarization.
- Streamlit document selection.
- Both summarization methods through the Streamlit interface.

## Technologies Used

- Python
- LangChain
- Streamlit
- Gemini LLM
- PyPDF
- Requests
- BeautifulSoup

## Conclusion

Successfully implemented document loading and AI-powered summarization in StudyBuddy AI. The application can process documents and generate summaries using both Stuff and Map-Reduce techniques.