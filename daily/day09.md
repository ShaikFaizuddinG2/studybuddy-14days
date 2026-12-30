# Day 09: Document Chunking & Embeddings

## Objective
To understand how documents are divided into smaller chunks, generate vector embeddings using Google Gemini, and measure semantic similarity between sentences using cosine similarity.

## 1. Document Loading

Loaded PDF documents from the `daily/data` folder using the existing document loader.

**Documents loaded:** 3

The document loader extracts text from PDF files and stores source information as metadata.

## 2. Text Chunking

Used `RecursiveCharacterTextSplitter` to divide documents into smaller chunks.

Experimented with three different chunk sizes:

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 7,683 |
| 1000 | 1,673 |
| 2000 | 786 |

### Observations
- A smaller chunk size creates more chunks and provides more granular text segments.
- A larger chunk size creates fewer chunks and retains more surrounding context.
- Chunk size affects the number of embeddings required and the amount of context available during retrieval.

## 3. Generating Embeddings

Used the Google Gemini embedding model:

`gemini-embedding-001`

Generated embeddings for the following six sentences:

1. Machine learning helps computers learn from data.
2. AI enables machines to perform intelligent tasks.
3. Deep learning uses neural networks.
4. Python is a popular programming language.
5. Data science involves analyzing information.
6. Neural networks are inspired by the human brain.

Each sentence was converted into a numerical vector representation.

## 4. Cosine Similarity

Used `cosine_similarity` from `sklearn.metrics.pairwise` to calculate the similarity between sentence embeddings.

The experiment generated a 6 × 6 cosine similarity matrix.

### Key Observations
- Deep Learning and Neural Networks showed a high similarity of approximately **0.923**.
- Machine Learning and AI showed a similarity of approximately **0.896**.
- Machine Learning and Deep Learning showed a similarity of approximately **0.892**.
- Python and Data Science showed a similarity of approximately **0.813**.

Higher cosine similarity indicates that two sentences have more similar semantic meanings.

## 5. Technologies Used

- Python
- LangChain
- Google Gemini Embeddings
- Scikit-learn
- Recursive Character Text Splitter
- PyPDF

## 6. Files Created

- `studybuddy/kb.py` – Implements document loading, chunking, embedding generation and cosine similarity.
- `daily/day09.md` – Documents the experiment and observations.

## 7. Learning Outcomes

- Understood document chunking and its importance in RAG applications.
- Explored the impact of different chunk sizes.
- Learned how text is converted into vector embeddings.
- Used cosine similarity to compare semantic relationships.
- Understood how embeddings can support semantic search and information retrieval.

## Conclusion

Successfully completed the document chunking and embedding experiment. Learned how documents can be divided into manageable chunks, converted into vector representations, and compared using cosine similarity. These concepts form an important foundation for building Retrieval-Augmented Generation (RAG) applications.