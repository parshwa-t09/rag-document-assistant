
import math
from app.embedding_service import generate_embedding


def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(a ** 2 for a in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(b ** 2 for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


if __name__ == "__main__":

    question = "How many vacation days do I get?"

    documents = [
        "Employees receive 24 paid leaves per year.",
        "Employees must serve a notice period of 60 days.",
        "Python is a programming language."
    ]

    query_embedding = generate_embedding(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    print("Question:", question)

    for document in documents:

        document_embedding = generate_embedding(document)

        score = cosine_similarity(
            query_embedding,
            document_embedding
        )

        print("\nDocument:", document)
        print(f"Similarity score: {score:.4f}")
