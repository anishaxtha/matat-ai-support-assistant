
import chromadb

from ingest import document_loader
from chunking import chunk_documents
from embedding import generate_embeddings


client = chromadb.PersistentClient(path="./chroma_db")


collection = client.get_or_create_collection(
    name="tavor_knowledge_base",
    metadata={"hnsw:space": "cosine"}
)


def store_embeddings(chunks, embeddings):

    for i in range(len(chunks)):

        collection.upsert(
            ids=[f"chunk_{i}"],
            documents=[chunks[i]["content"]],
            embeddings=[embeddings[i].tolist()],
            metadatas=[
                {"document": chunks[i]["document"]}
            ]
        )

    print("All embeddings stored successfully!")



if __name__ == "__main__":

    documents = document_loader()

    chunks = chunk_documents(documents)

    embeddings = generate_embeddings(chunks)

    store_embeddings(chunks, embeddings)

    print("Total number of records:", collection.count())
