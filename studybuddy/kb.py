import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

from studybuddy.loaders import load_all

load_dotenv()


# 1. Load Documents
def load_documents():
    return load_all()


# 2. Split Documents
def split_docs(docs, chunk_size=1000, chunk_overlap=100):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    for doc in docs:
        split_texts = splitter.split_text(doc["content"])

        for text in split_texts:
            chunks.append({
                "content": text,
                "metadata": doc["metadata"]
            })

    return chunks


# 3. Initialize Embeddings
def get_embeddings():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env")

    return GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=api_key
    )


# 4. Generate Embeddings
def generate_embeddings(sentences):

    embeddings = get_embeddings()
    return embeddings.embed_documents(sentences)


# 5. Calculate Cosine Similarity
def calculate_similarity(embeddings):

    return cosine_similarity(embeddings)


# 6. Main Experiment
if __name__ == "__main__":

    docs = load_documents()

    print(f"Documents loaded: {len(docs)}")

    for size in [300, 1000, 2000]:

        chunks = split_docs(docs, chunk_size=size)

        print(f"\nChunk size: {size}")
        print(f"Total chunks: {len(chunks)}")

    sentences = [
        "Machine learning helps computers learn from data.",
        "AI enables machines to perform intelligent tasks.",
        "Deep learning uses neural networks.",
        "Python is a popular programming language.",
        "Data science involves analyzing information.",
        "Neural networks are inspired by the human brain."
    ]

    vectors = generate_embeddings(sentences)

    similarity = calculate_similarity(vectors)

    print("\nCosine Similarity Matrix:")
    print(similarity.round(3))
