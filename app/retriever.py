
from app.vector_store import collection
from app.embedding_service import generate_embedding


def retrieve_documents(question, top_k=3):

    total_records = collection.count()

    if total_records == 0:
        return []

    query_embedding = generate_embedding(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_records),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        retrieved_documents.append({
            "text": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "chunk_id": metadata["chunk_id"],
            "distance": distance,
            "similarity": 1 - distance
        })

    return retrieved_documents


if __name__ == "__main__":

    question = input("Enter your question: ")

    results = retrieve_documents(question)

    for rank, result in enumerate(results, start=1):

        print(f"\nRank: {rank}")
        print(f"Source: {result['source']}")
        print(f"Page: {result['page']}")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Distance: {result['distance']:.4f}")
        print(f"Similarity: {result['similarity']:.4f}")
        print(f"Text: {result['text']}")

from app.vector_store import collection
from app.embedding_service import generate_embedding


def retrieve_documents(
    question,
    top_k=3,
    similarity_threshold=0.65
):

    total_records = collection.count()

    if total_records == 0:
        return []

    query_embedding = generate_embedding(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_records),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        similarity = 1 - distance

        if similarity >= similarity_threshold:

            retrieved_documents.append({
                "text": text,
                "source": metadata["source"],
                "page": metadata["page"],
                "chunk_id": metadata["chunk_id"],
                "distance": distance,
                "similarity": similarity
            })

    return retrieved_documents


if __name__ == "__main__":

    question = input("Enter your question: ")

    results = retrieve_documents(question)

    if not results:
        print("No relevant information found.")

    else:

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print(f"Source: {result['source']}")
            print(f"Page: {result['page']}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Distance: {result['distance']:.4f}")
            print(f"Similarity: {result['similarity']:.4f}")
            print(f"Text: {result['text']}")
