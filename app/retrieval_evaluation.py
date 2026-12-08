
from app.retriever import retrieve_documents


questions = [
    "How many vacation days do I get?",
    "Can I work from home?",
    "What is the notice period?",
    "What is the CEO's salary?"
]


for question in questions:

    print("\n" + "=" * 60)
    print("Question:", question)

    results = retrieve_documents(question, top_k=3)

    for rank, result in enumerate(results, start=1):

        print(
            f"Rank: {rank} | "
            f"Page: {result['page']} | "
            f"Similarity: {result['similarity']:.4f}"
        )
