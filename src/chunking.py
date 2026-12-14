
from ingest import document_loader


def split_text(text, chunk_size=100, overlap=20):
    paragraphs = text.split("\n\n")
    chunks = []
    current_chunk = []

    for paragraph in paragraphs:

        words = paragraph.split()
        current_words = " ".join(current_chunk).split()

        if len(current_words) + len(words) <= chunk_size:
            current_chunk.append(paragraph)

        else:
            if current_chunk:
                chunks.append("\n\n".join(current_chunk))

            current_chunk = [paragraph]

    if current_chunk:
        chunks.append("\n\n".join(current_chunk))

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
