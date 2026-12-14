
from embedding import model
from vector_store import collection


def search_documents(question):
    question_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=10
    )

    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

        retrieved_chunks.append({
            "document": results["metadatas"][0][i]["document"],
            "content": results["documents"][0][i]
        })

    return retrieved_chunks


if __name__ == "__main__":

    question = input("Enter your question: ")

    retrieved_chunks = search_documents(question)

    print("\nRetrieved Results:")

    for chunk in retrieved_chunks:

        print("\nSource:", chunk["document"])
        print("Content:", chunk["content"])
