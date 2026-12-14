
from embedding import model
from vector_store import collection


def search_documents(question):
    question_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=10
    )

    for i in range(len(results["documents"][0])):

        print("\nResult:", i + 1)

        print("Source:", results["metadatas"][0][i]["document"])

        print("Content:", results["documents"][0][i])


if __name__ == "__main__":

    question = input("Enter your question: ")

    search_documents(question)
