
from app.pdf_loader import extract_pdf_text


def create_chunks(documents, chunk_size=120, chunk_overlap=20):

    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []
    step = chunk_size - chunk_overlap

    for document in documents:
        words = document["text"].split()

        for start in range(0, len(words), step):
            end = start + chunk_size

            chunk_text = " ".join(words[start:end])

            chunks.append({
                "chunk_id": len(chunks) + 1,
                "page": document["page"],
                "text": chunk_text
            })

            if end >= len(words):
                break

    return chunks


if __name__ == "__main__":
    documents = extract_pdf_text("data/company_policy.pdf")
    chunks = create_chunks(documents)

    print(f"Total pages: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks[:3]:
        print(f"\nChunk ID: {chunk['chunk_id']}")
        print(f"Page: {chunk['page']}")
        print(f"Text: {chunk['text']}")
