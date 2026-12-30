# Day 10 – Vector Database and Semantic Retrieval

## Objective
Implemented a persistent vector database using ChromaDB and performed semantic retrieval using Google Gemini Embeddings.

## Implementation

- Used ChromaDB as the vector database.
- Used `gemini-embedding-001` for generating embeddings.
- Implemented persistent storage using the `chroma_db` directory.
- Added unique chunk IDs using SHA-256 hashing to prevent duplicate indexing.
- Preserved source file and page number metadata.
- Implemented similarity search and Maximum Marginal Relevance (MMR).

## Five Retrieval Questions and Results

### Question 1
**What is an intelligent agent in artificial intelligence?**

- Source: Introduction to AI.pdf
- Page: 3
- Result: Explained rational agents, goals, environments, sensors and actuators.

### Question 2
**What are the characteristics of a rational agent?**

- Source: Introduction to AI.pdf
- Page: 3
- Result: Explained how rational agents aim to achieve the best expected outcome based on their goals.

### Question 3
**What is supervised learning?**

- Source: Introduction to ML.pdf
- Page: 117
- Result: Introduced supervised learning as learning an input-to-output mapping.

### Question 4
**How does unsupervised learning work?**

- Source: Introduction to ML.pdf
- Page: 141
- Result: Explained learning from unlabeled data and identifying groups through clustering.

### Question 5
**What is deep learning and how are neural networks used?**

- Source: Introduction to DL.pdf
- Page: 2
- Result: Described neural networks as machine learning architectures using stacks of linear transformations and nonlinearities.

## Retrieval Evaluation

Manually checked all five questions.

- Relevant retrievals: 5/5
- Verification rate: 100%

## Similarity Search vs MMR

Test query: What is supervised learning?

| Search Method | k | Retrieved Pages |
|---|---:|---|
| Similarity | 2 | 117, 134 |
| Similarity | 6 | 117, 134, 123, 118, 153, 124 |
| MMR | 2 | 117, 139 |
| MMR | 6 | 117, 134, 123, 149, 131, 139 |

### Observations

**Similarity Search**
- Retrieves chunks with the highest similarity to the query.
- Increasing k from 2 to 6 provides more supporting information.

**MMR Search**
- Balances relevance and diversity.
- Helps retrieve different perspectives instead of repeatedly returning similar chunks.

## Conclusion

Successfully implemented a persistent ChromaDB vector database and tested semantic retrieval across AI, Machine Learning and Deep Learning documents.

The system retrieved relevant information with source and page metadata and demonstrated the differences between similarity search and MMR.