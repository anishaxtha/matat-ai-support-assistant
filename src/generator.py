import os

from dotenv import load_dotenv
from google import genai

from retrieval import search_documents

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key=api_key)


def generate_answer(question, context):

    prompt = f"""
    You are a customer support assistant for Tavor Trail Gear.

    Answer the user's question using ONLY the provided context.

    If the answer is not available in the context,
    say that you do not know.

    Respond in the same language as the user's question.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text



if __name__ == "__main__":

    print("Welcome to Tavor Trail Gear Customer Support!")

    question = input("\nEnter your question: ")

    retrieved_chunks = search_documents(question)

    context = "\n\n".join(
        f"Source: {chunk['document']}\n{chunk['content']}"
        for chunk in retrieved_chunks
    )

    print("\nRetrieved Context:")
    print(context)
    answer = generate_answer(question, context)

    print("\nGenerated Answer:")
    print(answer)