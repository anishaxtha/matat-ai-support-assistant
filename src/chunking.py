
from ingest import document_loader


def split_text(text, chunk_size=100, overlap=20):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def chunk_documents(documents):
    all_chunks = []

    for document in documents:
        text_chunks = split_text(document["content"])

        for chunk in text_chunks:
            all_chunks.append({
                "document": document["document"],
                "content": chunk
            })

    return all_chunks


if __name__ == "__main__":
    documents = document_loader()
    chunks = chunk_documents(documents)

    print(f"Loaded all {len(documents)} documents")
    print(f"Total number of chunks created: {len(chunks)}")

    for chunk in chunks:
        print(f"\nSource: {chunk['document']}")
        print(f"Content: {chunk['content'][:150]}")
