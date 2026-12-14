
from sentence_transformers import SentenceTransformer

from ingest import document_loader
from chunking import chunk_documents


MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(chunks):
    texts = [chunk["content"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":
    
    documents = document_loader()
    chunks = chunk_documents(documents)
    embeddings = generate_embeddings(chunks)

    print(f"\nTotal chunks: {len(chunks)}")
    print(f"Total embeddings generated: {len(embeddings)}")
    print(f"Embedding dimensions: {embeddings.shape}")

    print("\nFirst embedding:")
    print(embeddings[0])
